#!/usr/bin/env bash
# Weekly database backup: pg_dump -> check -> encrypt with a PUBLIC age key. Used by .github/workflows/backup.yml.
# Needs two environment variables (GitHub Actions secrets): SUPABASE_DB_URL and BACKUP_PUBLIC_KEY (an age public key).
# It never prints the database URL, host, user or password, and it never leaves an unencrypted dump in OUT_DIR.
# Optional: OUT_DIR (default backup-out), BACKUP_SCHEMAS (default "public auth"), WORK_DIR (default a temp folder).
set -euo pipefail
set +x
: "${SUPABASE_DB_URL:?the SUPABASE_DB_URL secret is missing (see docs/backup.md)}"
: "${BACKUP_PUBLIC_KEY:?the BACKUP_PUBLIC_KEY secret is missing (see docs/backup.md)}"
OUT_DIR="${OUT_DIR:-backup-out}"; SCHEMAS="${BACKUP_SCHEMAS:-public auth}"
WORK_DIR="${WORK_DIR:-$(mktemp -d)}"; chmod 700 "$WORK_DIR"
mkdir -p "$OUT_DIR"
trap 'rm -rf "$WORK_DIR"' EXIT

# 1. The key must be a PUBLIC age key. A private key (AGE-SECRET-KEY-...) in this secret is refused.
case "$BACKUP_PUBLIC_KEY" in *SECRET*) echo "BACKUP_PUBLIC_KEY looks like a PRIVATE key. Put only the public key (starts with age1) there."; exit 1;; esac
if ! printf '%s' "$BACKUP_PUBLIC_KEY" | grep -Eq '^age1[0-9a-z]{50,}$'; then
  echo "BACKUP_PUBLIC_KEY is not an age public key (it should start with age1 and have no spaces)."; exit 1
fi

# 2. Hide the connection details from the log, even if a tool prints them in an error message.
if [ -n "${GITHUB_ACTIONS:-}" ]; then
  python3 - <<'PY'
import os, urllib.parse as u
p = u.urlparse(os.environ["SUPABASE_DB_URL"])
for v in {p.hostname, p.username, p.password, u.unquote(p.password or ""), p.netloc, os.environ["SUPABASE_DB_URL"]}:
    if v: print("::add-mask::" + v)
PY
fi
scrub() {   # print stdin with the URL, host, user and password removed (works outside GitHub too)
  python3 -c '
import os, sys, urllib.parse as u
t = sys.stdin.read(); p = u.urlparse(os.environ["SUPABASE_DB_URL"])
for v in sorted({os.environ["SUPABASE_DB_URL"], p.netloc, p.hostname, p.username, p.password, u.unquote(p.password or "")} - {None, ""}, key=len, reverse=True):
    t = t.replace(v, "***")
sys.stdout.write(t)'
}

# 3. Dump (custom format, no owners or grants so it restores into any new project).
STAMP="$(date -u +%Y-%m-%d)"; DUMP="$WORK_DIR/aptisetu-db-$STAMP.dump"
args=(--format=custom --no-owner --no-privileges --file="$DUMP")
for s in $SCHEMAS; do args+=("--schema=$s"); done
echo "pg_dump: starting (schemas: $SCHEMAS)"
if ! pg_dump "${args[@]}" "$SUPABASE_DB_URL" 2> "$WORK_DIR/err.txt"; then
  echo "pg_dump FAILED. Message (connection details removed):"; scrub < "$WORK_DIR/err.txt" | head -20; exit 1
fi
scrub < "$WORK_DIR/err.txt" | head -5 || true

# 4. Check the dump is real before trusting it: readable, has table data, and is not tiny.
SIZE="$(wc -c < "$DUMP")"
[ "$SIZE" -gt 5000 ] || { echo "The dump is only $SIZE bytes, which is too small. Not saving it."; exit 1; }
pg_restore --list "$DUMP" > "$WORK_DIR/list.txt" || { echo "pg_restore cannot read the dump."; exit 1; }
grep -q 'TABLE DATA' "$WORK_DIR/list.txt" || { echo "The dump has no table data. Not saving it."; exit 1; }
echo "dump ok: $SIZE bytes, $(grep -c 'TABLE DATA' "$WORK_DIR/list.txt") tables with data"

# 5. Encrypt with the public key. Only the .age file leaves the work folder.
OUT="$OUT_DIR/aptisetu-db-$STAMP.dump.age"
age --recipient "$BACKUP_PUBLIC_KEY" --output "$OUT" "$DUMP"
head -c 22 "$OUT" | grep -q '^age-encryption.org/v1' || { echo "Encryption check failed. Removing output."; rm -f "$OUT"; exit 1; }
echo "encrypted: $(basename "$OUT") ($(wc -c < "$OUT") bytes)"
if [ -n "${GITHUB_OUTPUT:-}" ]; then
  { echo "file=$(basename "$OUT")"; echo "bytes=$(wc -c < "$OUT")"; echo "stamp=$STAMP"; } >> "$GITHUB_OUTPUT"
fi
