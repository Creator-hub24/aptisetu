# Weekly database backup (Option A)

Supabase's free plan has **no downloadable backups**, so this repository makes its own.
Every **Sunday at 3:30 am IST**, GitHub copies the AptiSetu Supabase database, **locks the copy with your public key**,
and keeps the locked file for **30 days**. After every run (success **or** failure), GitHub posts a comment on an issue
called **"Weekly backup status"**, and GitHub emails you about it.

Files: `.github/workflows/backup.yml` (the schedule) and `tools/backup_db.sh` (the work).
The workflow runs only on the schedule and when you click *Run workflow*. It never runs on pull requests.

## How safe is it? (read this once)

- The repository is **public**. GitHub lets **any logged-in GitHub user** download workflow artifacts of a public
  repository. So the backup is **not private by hiding it; it is private because it is encrypted.**
  Only the **private key** (which stays on your own computer) can open it.
- If you lose the private key, **the backups cannot be opened by anyone**. Keep two copies (see step 1).
- The backup contains the database tables **`public`** (AptiSetu's and the other app's tables in the shared project)
  and **`auth`** (login emails). That is personal data, so never share the private key and never save an unlocked
  copy in a shared place.
- Only the **public** key is ever put in GitHub. A **private** key pasted by mistake is refused by the script.
- The database address and password are GitHub *secrets*. The script never prints them (they are also scrubbed from
  error messages).

## One-time setup (about 15 minutes, on your own computer)

### Step 1: make the key pair (keep the private key OFF GitHub)

1. Install **age** (a small free tool):
   - Windows: open PowerShell and run `winget install FiloSottile.age`
   - Mac: `brew install age`
   - Linux: `sudo apt install age`
2. Open a terminal in a private folder (not inside any GitHub project) and run:
   ```
   age-keygen -o aptisetu-backup-key.txt
   ```
3. It prints a line like `Public key: age1abc...xyz`. **That one line is the public key.** Copy it.
4. The file `aptisetu-backup-key.txt` is the **private key** (it contains `AGE-SECRET-KEY-...`).
   Save it in your password manager **and** one more safe place (for example a pen drive at home).
   **Never upload it to GitHub, Drive links, chat or email.**

### Step 2: get the database address (the "Session pooler" one)

GitHub's machines can only use the internet address type IPv4, while Supabase's *direct* address is IPv6 only. So use
the **Session pooler** address:

1. Open the Supabase dashboard → your AptiSetu project → click **Connect** (top bar).
2. Choose **Session pooler** (not "Direct connection", not "Transaction pooler").
3. Copy the **URI**. It looks like `postgresql://postgres.xxxx:[YOUR-PASSWORD]@aws-0-...pooler.supabase.com:5432/postgres`.
4. Replace `[YOUR-PASSWORD]` with the database password. If the password has special characters (`@ # / ? %`), they must be
   written in "URL form" (for example `@` becomes `%40`). If you do not remember the password:
   Project Settings → Database → *Reset database password*. **Careful: the project is shared with another app, and
   anything that uses this password (including `tools/deploy_supabase.sh`) must be updated too.**

### Step 3: add the two secrets in GitHub

1. Open the repository on GitHub → **Settings** → **Secrets and variables** → **Actions**.
2. Click **New repository secret**.
   - Name: `SUPABASE_DB_URL` — Secret: the full address from step 2 → **Add secret**.
3. Click **New repository secret** again.
   - Name: `BACKUP_PUBLIC_KEY` — Secret: the public key line from step 1 (starts with `age1`) → **Add secret**.

(A *secret* can never be read again on GitHub, only replaced. That is normal.)

### Step 4: make sure you get the emails

1. Top-right of GitHub: your picture → **Settings** → **Notifications**. Make sure email is on for
   "Participating, @mentions and custom".
2. The issue is assigned to you and mentions you, so you are notified even if you do not "watch" the repository.
3. On the first run the workflow creates the issue. Keep it **open**. Do not mute it.

## Test it (do this right after the setup PR is merged)

The *Run workflow* button only appears after this change is in `main`.

1. Repository → **Actions** tab → left list: **Weekly database backup** → **Run workflow** (green button) → **Run workflow**.
2. Wait about 2 to 5 minutes. Click the run. Both steps ("backup" and "notify") should be green.
3. Check the **Issues** tab: there is a new issue **Weekly backup status** with a comment "✅ Backup OK ..." and you should
   get an email.
4. In the run page, scroll to **Artifacts**: you will see `aptisetu-db-backup-YYYY-MM-DD`. Download it, unzip it, and you
   will find a `.dump.age` file.
5. **Do a restore test once** (below), so you know the key works.

## How to restore

You need: the `.dump.age` file, your private key file, and `age` and PostgreSQL tools (`pg_restore`, `psql`).

1. Unlock the file:
   ```
   age --decrypt -i aptisetu-backup-key.txt -o aptisetu.dump aptisetu-db-YYYY-MM-DD.dump.age
   ```
2. Look inside without changing anything: `pg_restore --list aptisetu.dump | head -50`
3. Restore into an **empty** database (a new Supabase project, or a local PostgreSQL), never over the live one by accident:
   ```
   pg_restore --no-owner --no-privileges --dbname "postgresql://USER:PASSWORD@HOST:5432/postgres" aptisetu.dump
   ```
   - To get back only AptiSetu's own tables and data, add `--schema=public`.
   - A new Supabase project already has its own empty `auth` tables. If `auth` gives "already exists" errors, restore
     `--schema=public` only, and ask users to log in again (their email magic links will recreate their login).
   - Then run the SQL files in `supabase/migrations/` that you need (see `supabase/README.md`) if anything is missing.
4. Delete the unlocked `aptisetu.dump` when finished.

A quick local test needs no cloud: `docker run -e POSTGRES_PASSWORD=x -p 5433:5432 postgres:17`, then restore into
`postgresql://postgres:x@localhost:5433/postgres`.

## If a backup fails

You will get an email "Backup FAILED". Open the run link and read the red step. Usual causes:

| Message | What to do |
|---------|-----------|
| `the SUPABASE_DB_URL secret is missing` / `BACKUP_PUBLIC_KEY ... missing` | Add the secret (step 3). |
| `BACKUP_PUBLIC_KEY is not an age public key` | The secret should be one line starting with `age1`. Re-copy it. |
| `looks like a PRIVATE key` | You pasted the wrong line. Put only the `age1...` public key. Treat that private key as exposed: make a new pair. |
| `pg_dump FAILED ... password authentication failed` | The password changed or has special characters not written in URL form (step 2). Update the secret. |
| `pg_dump FAILED ... Network is unreachable` | You used the *Direct* address. Use the **Session pooler** one. |
| `pg_dump FAILED ... server version mismatch` | Supabase moved to a newer PostgreSQL. Raise `PG_MAJOR` at the top of `backup.yml` (a PR). |
| Dump "too small" or "no table data" | Something is wrong with the database or the user; do not ignore it. Open the run and tell the AI reviewer. |

**No email for two weeks?** Check the Actions tab. GitHub switches off scheduled workflows in a public repository after
60 days with no repository activity; if that happens, open the workflow and click **Enable workflow**.

## Other settings

- **Keep for longer than 30 days?** Change `retention-days` in `backup.yml` (maximum 90 on the free plan), or download the
  newest backup yourself once a month and keep it with your private key's backup.
- **Change the day or time:** edit the `cron` line (times are in UTC; IST is 5 hours 30 minutes ahead).
- **Which schemas:** `public auth` by default. Change with the `BACKUP_SCHEMAS` environment variable in the workflow.
- **Storage files** (uploaded images) are not part of a database backup. AptiSetu does not use Supabase Storage today.
