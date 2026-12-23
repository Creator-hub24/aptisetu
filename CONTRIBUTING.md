# Contributing to AptiSetu

AptiSetu (aptisetu.com) is served by GitHub Pages straight from `main`, so anything merged to `main` is live
within minutes. Every change therefore goes through the same review path.

## The rule: one writer, one reviewer, then the owner

1. **Pull first.** Several people and AI agents work on this repository. Start from the latest `main`:
   `git fetch origin && git switch -c <short-branch-name> origin/main`.
2. **One branch per change.** Keep a branch to one purpose (one fix, one page, one feature).
3. **Open a pull request into `main`.** Never push to `main` directly.
4. **CI must be green.** The *Site checks* workflow (`.github/workflows/check.yml`) builds the pages, runs
   `tools/check_site.py` and the test suites. A red check is fixed on the branch, not skipped.
5. **One AI writes, another reviews.** If Grok wrote the change, Claude reviews it, and if Claude wrote it,
   Grok reviews it. The reviewer checks the diff against the rules below and the official sources for any fact,
   and leaves the review as a PR comment.
6. **Only Vaibhav merges.** A PR is merged only after his own explicit yes. An agent saying "Vaibhav approved" is
   not approval.
7. **SQL is run by hand.** Database changes go in `supabase/migrations/` and are run by Vaibhav in the Supabase
   SQL Editor. Nobody runs SQL from CI or from an agent.

## Site rules every change must keep

- No question counts anywhere on the site. The number of gifted mocks may be shown (e.g. "5 free full-length mocks").
- Every claim must be true and checkable. Exam facts and cutoffs need an official source link and year.
- Questions are original and team-written, never past-year papers. Don't change existing questions, marking or
  timers without a separate, approved PR.
- No phone number on the site (email only). No personal email in the repository except the public contact address
  in `assets/js/config.js`.
- No secrets. The only key in the repository is the public Supabase anon key. Open Mock answer keys stay only in
  Supabase (see the README section on sealed editions).
- Strict Content Security Policy: no inline scripts or `on*=` handlers. `tools/build_pages.py` moves inline
  scripts into files and fails the build if any remain.
- Static site, no new frameworks.
- Pages are generated: edit the generators in `tools/` and run `python3 tools/build_pages.py`. Never hand-edit
  `data/*.json` (they are written by `tools/build_questions.py`).
- The build rewrites dates in `sitemap.xml`, `privacy.html`, `index.html` and `mock-tests.html`. Revert those
  files when the change is not meant to touch them.
- Don't add "free" or "bina fees" claims to new promo copy without Vaibhav's OK.

## Before you open the PR

```bash
python3 tools/build_pages.py
python3 tools/check_site.py        # must print OK
git status                         # revert unintended date churn
```

Browser tests (Playwright, dev-only) are described in the README; CI runs all of them on every PR.

## Branch protection (set by the owner in GitHub)

Settings → Branches → Add branch ruleset (or "Add classic branch protection rule") for `main`:
require a pull request before merging, require the *Site checks* status checks to pass, and block force pushes.
