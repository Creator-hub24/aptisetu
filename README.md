# AptiSetu

**Aptitude se Selection tak ka Setu.** [aptisetu.com](https://aptisetu.com/) is an exam-practice website for
Indian students preparing for **CAT, CUET (UG), Bank and SSC exams and campus placements**. It offers timed practice
with real exam marking and a worked solution for every question, and you can start without an account.

All questions are original and written by the AptiSetu team (no past-year papers). AptiSetu is independent and
not affiliated with NTA, the IIMs, IBPS, SBI, SSC or any exam body.

## Features

- **CAT:** VARC, DILR and QA topic practice, 40-minute sectionals with CAT marking (+3 / −1, no negative for TITA),
  full-length three-section mocks, and levelled practice sets (Easy → Medium → Hard) that unlock as you finish them.
- **CUET (UG):** General Aptitude Test, English and Mathematics sectionals and practice sets with NTA-style marking.
- **Bank and SSC:** Quant, Reasoning and Data Interpretation quizzes and timed sets that follow the official
  sectional patterns, with an English / हिंदी toggle for solutions.
- **Placements:** a topic hub for the aptitude round of campus and IT-services hiring tests.
- **Quant Lab and Reasoning Lab:** visual explainers and software-generated practice, each question type checked
  against an independent solver.
- **Revision:** formula sheets (printable), formula flashcards, guides, a searchable question bank with one page per
  question, and *Today's 10* (the same daily ten for everyone).
- **Guidance:** *After 12* and *After Graduation* pages comparing courses, entrance exams and outcomes, each row
  reviewed against official sources, with the date of the last review on the page.
- **Optional login** (email magic link) to save scores, unlock practice-set levels and keep history across
  devices. Without login, progress stays in the browser.

## Tech

- **Static site:** plain HTML, CSS and JavaScript on **GitHub Pages**. No framework and no client build step.
- **Generators (Python):** `tools/build_pages.py` writes every page from the generators in `tools/`;
  `tools/build_questions.py` writes the question JSON and checks every answer (numeric answers recomputed, puzzles
  and DILR sets brute-forced to a unique solution).
- **Security:** a strict Content Security Policy on every page (no inline scripts; the build fails if one appears).
- **Backend:** **Supabase** (Auth + Postgres with Row Level Security). The browser uses only the public anon key.
  SQL lives in `supabase/migrations/` (see `supabase/README.md`).
- **Analytics:** **GoatCounter**: privacy-friendly visitor counts, no cookies, no personal data.
- **Payments:** an *AptiSetu Pass* with Razorpay is built but **switched off** (`PAYMENTS_ENABLED: "off"`);
  everything on the site is open to use.
- **Tests:** Python site checks (`tools/check_site.py`), Node unit tests, pglite SQL tests and Playwright browser
  tests (light/dark, mobile/desktop, accessibility contrast), run in GitHub Actions.

## Run it locally

```bash
git clone https://github.com/Creator-hub24/aptisetu.git && cd aptisetu
python3 -m http.server 8765          # then open http://localhost:8765
```

The pages fetch JSON, so open them through a local server, not `file://`.

To change content or pages:

```bash
python3 -m venv .venv && .venv/bin/pip install sympy
.venv/bin/python tools/build_questions.py   # only after editing question generators in tools/
python3 tools/build_pages.py                # regenerate the HTML pages
python3 tools/check_site.py                 # links, titles, sitemap, secrets: must print OK
```

Site settings (brand, URLs, social links, Supabase project) are in `assets/js/config.js`. Implementation notes for
each part of the site are in [docs/devlog.md](docs/devlog.md).

## Related

The [CAT/CLAT Adaptive Engine](https://cat-clat-adaptive-engine-gzkqrxpowaogew7ptmabip.streamlit.app/)
([code](https://github.com/Creator-hub24/cat-clat-adaptive-engine)) is a separate adaptive practice app:
rating-based levels per topic, trap explanations for every wrong option, error-log review and a weakness heatmap.

## Site rules

- **No question counts** anywhere on the site (site owner's rule). The number of gifted mocks may be shown (e.g. "5 free full-length mocks").

## Licence

The source code is under the [MIT licence](LICENSE). The question content (questions, options, answers, solutions
and explanations) is **not** covered by it: all rights reserved, see [CONTENT-LICENSE.md](CONTENT-LICENSE.md).
