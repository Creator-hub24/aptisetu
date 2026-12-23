# Supabase: database changes for AptiSetu

Project: `vicrsndyxrvbdfuotmqi` (the Supabase project is shared with other apps, so AptiSetu's tables use their own
names, e.g. `aptisetu_profiles`). Every database change lives in `migrations/` as one dated file.
Only Vaibhav runs SQL, by hand, in **Supabase → SQL Editor**. CI and agents never run SQL against the live project.

## Rules for migration files

- File name `YYYYMMDDNNNNNN_short_name.sql`; the number gives the run order. Never rename or reorder a file.
- A file that is already applied is not changed (only comments may be added). A fix goes in a **new** file.
- Every file is safe to run twice in a row: `create table if not exists`, `add column if not exists`,
  `create or replace function`, `drop policy if exists` before `create policy`, `drop constraint if exists` before
  `add constraint`, `on conflict` on inserts. `tests/supabase/rerun.test.mjs` checks this.
- Every file has a `-- rollback:` note near the top saying how to undo it (and what data that would delete).
- **No Open Mock answer key or solution is ever committed** for a sealed edition. `tools/open_mock_seed.py` writes
  those to the git-ignored `private/sql/*_KEY_PRIVATE.sql`, which is run by hand and never pushed.
  (Files 000004 and 000007 do contain keys, for the Nov 2026 editions that reused the public CAT Mock 5 and
  Mock 4, whose answers are already public in `data/cat/*.json`.)

## Run order

| # | File | What it does | Status on the live project |
|---|------|--------------|----------------------------|
| 1 | `20261028000001_set_progress.sql` | CAT practice-set progress table + RLS | applied |
| 2 | `20261028000002_accounts_history_pass.sql` | profiles, test history, passes, Open Mock tables and functions | applied |
| 3 | `20261028000003_pass_gating.sql` | `app_settings.pass_gating` switch (default off) | applied |
| 4 | `20261028000004_open_mock_seed.sql` | 1 Nov 2026 edition (CAT Mock 5) schedule + key | applied |
| 5 | `20261030000005_profile_location.sql` | optional city / state / exam + admin view | applied |
| 6 | `20261030000006_unranked_open_mock_pass_self.sql` | unranked Open Mock; `has_pass()`/`pass_ok()` without a uid | applied |
| 7 | `20261111000007_open_mock_2026_11_15.sql` | 15 Nov 2026 edition (CAT Mock 4) schedule + key | applied |
| 8 | `20261112000008_exam_set_progress.sql` | CUET / Bank / SSC set progress (section list, numeric score) | **NOT CONFIRMED** |
| 9 | `20261113000009_open_mock_sealed_review.sql` | sealed editions: `solution` column, `open_mock_review()` | applied |
| 10 | `20261113000010_open_mock_2026_11_22.sql` | 22 Nov 2026 edition schedule (key run separately from `private/`) | applied |

"Applied" is based on the site working as these files expect (logins, Open Mock scoring and review on
22 Nov 2026). File 8 has never been confirmed. Until it is run, CUET / Bank / SSC set results are not saved.
To check (read-only), run in the SQL Editor:

```sql
select pg_get_constraintdef(oid) from pg_constraint
where conrelid = 'public.set_progress'::regclass and conname = 'set_progress_section_check';
```

If the result lists `'cuet-gat'`, `'bank-quant'` and the other new sections, file 8 is applied. If it shows only
`'qa', 'varc', 'dilr'`, run file 8 once.

## Re-running an old file

Re-running the **newest** file is harmless. Re-running an **older** file after later ones can undo a later fix:

- `000002` re-creates `has_pass(uid)` (lets a user ask about another user's Pass) and re-grants the public
  leaderboard; `000003` re-creates `pass_ok(uid)` and then fails. Both were replaced by `000006`. If either is ever
  re-run, run `000006` straight after it.
- Rolling back an Open Mock edition deletes its attempts too (`on delete cascade`). The rollback notes say to check
  the attempt count first.

## Tests (pglite, no live database)

`node tests/supabase/sql.test.mjs`, `set_progress_exams.test.mjs`, `open_mock_sealed.test.mjs` and
`rerun.test.mjs` apply every file in order to an in-memory Postgres (needs `@electric-sql/pglite`).
