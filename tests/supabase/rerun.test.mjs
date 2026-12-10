// Re-run safety: each migration in supabase/migrations/, in order, is applied twice in a row without an error
// (so running the newest file again by mistake in the Supabase SQL Editor is harmless). Re-running an OLD file after
// later ones is a different case: see supabase/README.md (files 000002 and 000003 must be followed by 000006). Run: node tests/supabase/rerun.test.mjs
import { PGlite } from "@electric-sql/pglite"; import fs from "fs";
const db = new PGlite(); const D = new URL("../../supabase/migrations/", import.meta.url).pathname;
await db.exec(`create role anon; create role authenticated; create role service_role bypassrls; create schema auth; create table auth.users(id uuid primary key, email text, created_at timestamptz not null default now(), last_sign_in_at timestamptz);
create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('t.uid', true),'')::uuid $$;
grant usage on schema auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated; grant usage on schema public to anon, authenticated;`);
const files = fs.readdirSync(D).filter(f => f.endsWith(".sql")).sort(); let fail = 0;
for (const f of files) for (const pass of [1, 2]) {
  try { await db.exec(fs.readFileSync(D + f, "utf8")); console.log(`PASS run ${pass}: ${f}`); }
  catch (e) { fail++; console.log(`FAIL run ${pass}: ${f}: ${e.message}`); }
}
for (const f of files) if (!/^-- rollback:/m.test(fs.readFileSync(D + f, "utf8"))) { fail++; console.log(`FAIL ${f}: no "-- rollback:" note`); }
console.log(`${fail} failed`); process.exit(fail ? 1 : 0);
