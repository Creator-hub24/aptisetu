# Info pages, 404, sitemap and robots. Executed at the end of build_pages.py (shares its globals).
def info_head(crumb, h1, lead):
    return f"""<div class="page-head"><div class="container"><div class="breadcrumb"><a href="index.html">Home</a> / {crumb}</div>
<h1 style="font-size:clamp(1.8rem,4vw,2.6rem)">{h1}</h1><p class="muted" style="max-width:720px">{lead}</p></div></div>"""
def prose(inner): return f'<section style="padding-top:16px"><div class="container note" style="max-width:820px">{inner}</div></section>'
B=_esc.escape(BRAND)

# ---------- CONTACT ----------
btns=""
if EMAIL: btns+=f'<a class="btn" href="mailto:{A(EMAIL)}?subject={A(BRAND)}%20enquiry">📧 Email us</a>'
if FORM: btns+=f'<a class="btn btn-ghost" href="{A(FORM)}" target="_blank" rel="noopener">📝 Feedback form</a>'
reach=(f'<p>📧 <a href="mailto:{A(EMAIL)}">{_esc.escape(EMAIL)}</a></p>' if EMAIL else '')
if not btns: reach='<div class="notice">Contact details are coming soon.</div>'
page("contact.html","Contact",info_head("Contact","Contact us","Questions, feedback, a wrong answer you spotted, or a topic you'd like us to add? Get in touch.")+f"""
<section style="padding-top:16px"><div class="container" style="max-width:820px"><div class="card">
<h3>Reach us</h3>{reach}<p>📍 India (online)</p>
{f'<div class="cta-row" style="margin-bottom:0">{btns}</div>' if btns else ''}
</div>
<div class="card report-card" id="report" style="margin-top:16px"{'' if EMAIL else ' hidden'}>
<h3>Report a mistake or send feedback</h3>
<p class="muted" style="font-size:.92rem">Fill this in and press <b>Open email</b>: your email app opens with everything filled in. Nothing is sent or stored by this page.</p>
<form id="rp-form" class="form rp-form" novalidate>
<label>What is it about?<select id="rp-type"><option>Wrong answer or solution</option><option>Typo or unclear question</option><option>Topic request</option><option>Site problem</option><option>Other feedback</option></select></label>
<label>Question ID or page (optional)<input id="rp-qid" type="text" maxlength="120" placeholder="For example Q23, CQ104 or the page address"></label>
<label>Details<textarea id="rp-body" rows="5" required maxlength="3000" placeholder="What looks wrong, and what you expected"></textarea></label>
<div class="cta-row" style="margin:4px 0 0"><button type="submit" class="btn">Open email</button><button type="button" class="btn btn-ghost" id="rp-copy">Copy text</button></div>
<p id="rp-msg" class="muted" aria-live="polite" style="font-size:.9rem"></p>
</form>
<p class="muted" style="font-size:.88rem">No email app? Copy the text and send it to <b>{_esc.escape(EMAIL)}</b>. Every fix is listed on the <a href="corrections.html">corrections page</a>.</p>
</div></div></section>
""", desc=f"Contact {BRAND}: send feedback, report a wrong answer or suggest a topic.", extra='<script src="assets/js/contact.js"></script>')

# ---------- ABOUT ----------
page("about.html","About",info_head("About",f"About {B}","A free practice site for Indian students preparing for aptitude tests.")+prose(f"""
<p><span data-brand>{B}</span> helps students practise Quantitative Aptitude, Logical Reasoning, DILR and VARC for competitive exams and campus placements. It is free to use, and you can practise without an account. <a href="login.html">Log in (optional)</a> to save your results across devices.</p>
<p><b>About the name:</b> <span data-brand>{B}</span> (<a href="index.html">aptisetu.com</a>) is spelled A-P-T-I, for <i>aptitude</i>, and <i>setu</i> means bridge: the bridge from aptitude to selection. We are an independent practice site and have no connection with API Setu, the Government of India's API platform.</p>
<h3>What's on the site</h3><ul>
<li><b>Bank / SSC / Placements track:</b> <a href="quant.html">Quant</a>, <a href="reasoning.html">Reasoning</a> and <a href="dilr.html">DILR</a> pages with concept notes, formula sheets and <a href="practice.html?exam=general">timed quizzes</a>.</li>
<li><b>CAT track:</b> <a href="cat.html">VARC, DILR and QA</a> with 40-minute sectionals, MCQ and TITA questions and CAT marking.</li>
<li><b>CUET (UG) track:</b> <a href="cuet.html">General Aptitude Test, English and Mathematics</a> with +5 / −1 marking at the real pace.</li></ul>
<h3>Our questions</h3><p>Every question and passage on the site was written by our team. None are taken from past papers or any coaching material. Each comes with a worked solution, and our build process checks the answers automatically before anything is published. If you still spot a mistake, please <a href="contact.html">tell us</a>; see our <a href="corrections.html">corrections &amp; editorial policy</a>.</p>
<h3>Who makes it</h3><p><span data-brand>{B}</span> is made by Vaibhav Gupta, who has taught CAT and CLAT aptitude for six years, at a national coaching institute and at Edumaths360 in Prayagraj. Questions and solutions are written and checked by our team; see how we fix errors on the <a href="corrections.html">corrections page</a>. Write to <a href="mailto:{A(EMAIL)}">{_esc.escape(EMAIL)}</a>.</p>
<h3>Independent</h3><p><span data-brand>{B}</span> is an independent site. It is not affiliated with, endorsed by or connected to the National Testing Agency (NTA), the IIMs, IBPS, SBI, SSC or any other exam body or company. Exam names are used only to describe what the practice is for.</p>
"""), desc=f"About {BRAND}: a free, independent aptitude practice site with original questions for CAT, CUET (UG), Bank, SSC and placements.")

# ---------- FAQ ----------
# Feature status: Available now / Pilot / Coming soon. Counts come from the data (same rule as data/qindex.json).
_L = lambda c, t: f"<span class='status {c}'>{t}</span>"
STATUS_HTML = ("<ul class='status-list'>"
 f"<li>{_L('st-live','Available now')} Original practice questions, each with a worked solution and its own page in the <a href='q/index.html'>question bank</a>.</li>"
 f"<li>{_L('st-live','Available now')} Practice sets for CAT, CUET (UG), Bank and SSC; CAT 40-minute sectionals and {N_MOCKS} free full-length CAT mocks on the <a href='mock-tests.html'>Mock Tests page</a>.</li>"
 f"<li>{_L('st-live','Available now')} CUET (UG) sectionals and topic practice for the General Aptitude Test, English and Mathematics; Bank / SSC timed quizzes; Daily set; Quant Lab and Reasoning Lab.</li>"
 f"<li>{_L('st-live','Available now')} Optional login: saved test history, CAT set results and Open Mock scores across devices, with an optional profile.</li>"
 f"<li>{_L('st-pilot','Pilot')} <a href='open-mock.html'>Open Mock</a>: one CAT-pattern mock for everyone every Sunday. The current edition is unranked practice, with no leaderboard.</li>"
 f"<li>{_L('st-soon','Coming soon')} <a href='pass.html'>AptiSetu Pass</a> (not on sale), CUET Applied Mathematics (Section B2), and full mocks for Bank, SSC and GMAT.</li>"
 "</ul>")
faqs=[("How do I find AptiSetu? Search shows \"API Setu\"","Type <b>aptisetu.com</b> straight into your browser's address bar, or search for <b>AptiSetu aptitude practice</b>. The name is spelled A-P-T-I (from aptitude), not A-P-I. API Setu is a different, government website and is not connected to us."),("Is it free?","Yes. All notes, formula sheets and practice questions are free."),
("Do I need to sign up or log in?","No. Notes, quizzes, sectionals, the full mocks, the Open Mock and the first set of each section in the practice sets all work without an account. Log in only if you want your results saved to your account (so you can see them on any device) and to unlock the next levels of the practice sets. Login uses a one-time link sent to your email; there is no password."),
("What can I use today?", STATUS_HTML),
("How do the practice sets work?",f"CAT, CUET (UG), Bank and SSC sections have practice sets in three levels: Easy, then Medium, then Hard. Each set uses the real marking and a set timer: CAT {SETS_META['timers']['qa']} minutes ({SETS_META['timers']['dilr']} for DILR), CUET {XMETA['cuet']['sections']['gat']['timer']} minutes (half a paper at the official pace), Bank {XMETA['bank']['sections']['quant']['timer']} minutes per prelims section, SSC {XMETA['ssc']['sections']['maths']['timer']} minutes per Tier I section. A level unlocks when you have finished every ready set in the level before it. Sets we are still writing show <i>Coming soon</i>."),
("Which exams does it cover?","Three tracks: CAT (VARC, DILR, QA), CUET (UG) (General Aptitude Test, English, Mathematics), and Bank / SSC / Placements (Quant, Reasoning, DILR)."),
("How does timed mode work in the Bank / SSC quizzes?","Choose a section, an optional topic, the number of questions and the time per question (60, 90 or 120 seconds). The total time is shown as a countdown. You can move between questions, mark them for review, and see the score and worked solutions after you submit. CAT-style +3 / −1 marking is optional."),
("How do CAT sectionals work?","A CAT sectional is one section with a 40-minute countdown that submits automatically when time runs out. Marking is +3 for a correct answer, −1 for a wrong MCQ, and 0 for a wrong TITA or a blank. RC passages and DILR sets stay together."),
("How do CUET sectionals work?", ("Each paper (General Aptitude Test, English, Mathematics) gives a full 50-question sectional in 60 minutes" if min(CUETN.values()) >= 50 else "Up to 50 questions at the real pace of 72 seconds per question; where our bank has fewer than 50 questions, the sectional is shorter but keeps the same pace") + ", with +5 for a correct answer and −1 for a wrong one. See <a href=\"cuet.html\">what we cover</a> for each paper."),
("What is practice mode?","On the CAT and CUET tracks, practice mode has no countdown. You pick a topic, check each answer and see the full solution straight away."),
("Are these real exam questions?","No. All questions were written by our team, in the style of each exam. They are not taken from past papers or any coaching material."),
("Is my progress saved?","Yes, in two ways. <b>On this device</b> (always, no login): an unfinished quiz so you can resume it, your daily practice streak and your accuracy for each topic are kept in your browser's local storage. This is not sent to us and won't follow you to another phone or browser; delete it with <b>Reset my progress</b> on the <a href=\"practice.html\">Practice page</a> or by clearing this site's data. <b>In your account</b> (only if you log in): the score of each finished test, your CAT practice-set results and your Open Mock scores are saved so you can see them on <a href=\"account.html\">My account</a> from any device. The <a href=\"privacy.html\">privacy policy</a> lists exactly what is stored."),
("What is Quick start?","On the <a href=\"practice.html\">Practice page</a>, Quick start gives you a mixed set of Quant, Reasoning and DILR questions with 60 seconds each, in one tap."),
("Are you linked to NTA or the IIMs?","No. This is an independent site, not affiliated with NTA, the IIMs or any exam body. Always check official exam websites for dates and rules."),
("I found a mistake. What should I do?","Use the <b>⚑ Report an error</b> link under any question, or <a href=\"contact.html\">contact us</a> with the page and the question text. Fixes are listed on our <a href=\"corrections.html\">corrections page</a>.")]
page("faq.html","FAQ",info_head("FAQ","Frequently asked questions","Quick answers about how the site works.")+prose("".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in faqs)),
 desc=f"FAQ: how {BRAND} works. Free, no login needed; optional login saves your results across devices. CAT, CUET (UG) and Bank / SSC tracks, timed sectionals, marking and practice mode.")

# ---------- CORRECTIONS & EDITORIAL POLICY ----------
page("corrections.html","Corrections & Editorial Policy",info_head("Corrections","Corrections &amp; editorial policy","How our questions are made, how to report a mistake, and a public record of what we fixed.")+prose(f"""
<h3>How our questions are made</h3>
<p>Every question, passage and data set on <span data-brand>{B}</span> was written by our team. None are copied from past papers, coaching material or other websites. Each question has a worked solution, and our build process checks the stored answers automatically before anything is published. We are an independent site, not affiliated with NTA, the IIMs, IBPS, SBI, SSC or any exam body.</p>
<h3>Found a mistake?</h3>
<p>Every question on a quiz page, a sectional or a practice set has a <b>⚑ Report an error</b> link. It opens an email with the question ID and page already filled in, so you only need to say what looks wrong. You can also write to us from the <a href="contact.html">Contact page</a>. A wrong answer key, an unclear question, a typo or a broken chart are all worth reporting.</p>
<h3>What we do with a report</h3>
<ul><li>We check the question and its solution again.</li>
<li>If it is wrong, we fix it and add an entry to the log below, with the date and what changed.</li>
<li>If it is correct, we will explain why where we can, and improve the solution if it was unclear.</li></ul>
<p>Practice questions are written by people and can contain mistakes. If you are preparing for an exam, please treat our solutions as a study aid and cross-check anything that surprises you.</p>
<h3>Corrections log</h3>
<p class="muted">No corrections have been published yet. When we fix a reported mistake, it will be listed here with the date, the page, and what changed.</p>
"""), desc=f"How {BRAND} writes and checks its practice questions, how to report an error, and the public corrections log.")

# ---------- PRIVACY ----------
if GC: ANALYTICS = """<h3>Analytics</h3><p>We use <a href="https://www.goatcounter.com/" target="_blank" rel="noopener">GoatCounter</a>, a privacy-friendly, open-source analytics service, to count visits. It does not set cookies and does not collect personal information. We see only aggregate numbers: which pages are viewed, the referring website, campaign tags in links (utm_ parameters), and general browser, screen-size, country and (for visitors in India) state statistics.</p>
<p>We also count a few named events, such as a quiz or sectional being started, finished, or submitted automatically when time runs out (for example <code>sectional-start-cat-qa</code>). These events record only the event name, not your answers, scores or anything about you. See GoatCounter's privacy policy for how it handles data.</p>"""
else: ANALYTICS = "<h3>Analytics</h3><p>We don't use analytics today. If we add visitor counts in future, we will use a privacy-friendly tool that does not use cookies or collect personal data, and we will update this page first.</p>"
page("privacy.html","Privacy Policy",info_head("Privacy","Privacy policy",f"Last updated: {_dt.date.today().strftime('%d %B %Y')}")+prose(f"""
<p>This page explains what happens to your information when you use <span data-brand>{B}</span>. In short: you can use most of the site without giving us anything. If you log in, we store your email address, your test and set results and the optional profile details you choose to add (name, city, state, exam). We don't sell your data.</p>
<h3>Login (optional)</h3><p>Login is only needed to save your progress and unlock levels in the CAT practice sets, keep your test history across devices, and save your Open Mock scores. When you log in, we use <b>Supabase</b> (our login and database provider) to send you a one-time login link and to store:</p><ul><li>your <b>email address</b> (to log you in),</li><li>your <b>results</b>: CAT practice-set results (section, set number, score, total and the time you finished), your saved test history and your Open Mock scores, and</li><li>the <b>details listed in the account section below</b>, which are all optional.</li></ul><p>We use this to show your progress and unlock levels, to understand which exams and regions students prepare from, and to improve the site. We don't sell it, share it with advertisers or use it for marketing. To have your account and results deleted, email <a href="mailto:{EMAIL}">{EMAIL}</a> from the address you log in with. Supabase keeps a login session in your browser's local storage while you are logged in; logging out removes it.</p>
<h3>Your quiz answers and progress</h3><p>Quizzes run in your browser. Your answers are not sent to us, with one exception: when you are logged in and submit an <b>Open Mock</b> section, your answers for that section are sent to our server so it can score them (see below). Otherwise, when you are logged in, only the results listed in this policy (for example the final score of a CAT practice set or a saved test) are sent.</p>
<p>To let you resume an unfinished quiz and see your daily streak and topic-wise accuracy, the site saves this information in your browser's <b>local storage</b> on your device. It contains only quiz data (questions in progress, your answers, dates you practised and accuracy counts), never your name or contact details, and it is not sent to us or anyone else. You can delete it at any time with the <b>Reset my progress</b> button on the <a href="practice.html">Practice page</a>, or by clearing this site's data (cookies and site data) in your browser settings.</p>
<p>The <b>backup code</b> on the <a href="login.html#backup">Login page</a> is made in your browser from this local data so you can move it to another device. It is not sent to us. The <a href="quant-lab.html">Quant Lab</a> practice page likewise saves your answered and correct counts, best score and topic-wise accuracy in local storage on your device. This is never sent to us or anyone else. Its <b>Reset stats</b> button, or clearing site data, deletes it.</p>
<h3>Cookies</h3><p>The site does not set cookies. Local storage (above) is kept only on your device.</p>
<h3>Third-party services</h3><ul>
<li><b>Login and saved results:</b> handled by Supabase (supabase.com) when you log in. See Supabase's privacy policy for details.</li>
<li><b>Hosting:</b> the site is hosted on GitHub Pages. GitHub may log technical information such as your IP address when your browser requests a page. See GitHub's privacy statement for details.</li>
<li><b>Fonts:</b> fonts are loaded from Google Fonts, so your browser connects to Google's servers to download them. See Google's privacy policy for details.</li>
<li><b>Email:</b> if you email us (including through a "Report an error" link, which opens your own email app with the question ID filled in), we receive your email address and message and use them only to reply.</li></ul>
{ANALYTICS}
<h3 id="account-data">What we store when you have an account</h3>
<p>This applies only if you log in. The data is stored in our <b>Supabase</b> project (database hosted in India, Mumbai region). Only the site owner can open it, in Supabase's admin dashboard. Other students can never see it.</p>
<ul><li><b>Account:</b> your email address, and when you signed up and last logged in. Supabase's login service may also log technical details such as your IP address for security.</li>
<li><b>Profile (optional):</b> your name, and your city, state and the exam you are preparing for. You can leave any of these empty and change them on <a href="account.html">My account</a>.</li>
<li><b>Saved history:</b> the test name, score, maximum, accuracy, number of questions and time taken of each finished test, and your CAT practice-set results.</li>
<li><b>Open Mock:</b> when you submit a section, your answers for it are sent to our server to be scored. We store the score, number correct and wrong, and the time. The Open Mock is currently <b>unranked practice</b>: there is no public leaderboard, and other students cannot see your scores.</li>
<li><b>Why:</b> to show you your progress and saved scores, to support you if you write to us, and to see in total which exams and regions students prepare from so we know what to build next.</li></ul>
<p><b>Keeping and deleting:</b> we keep this while your account exists. To have your account and all of this data deleted, email <a href="mailto:{EMAIL}">{EMAIL}</a> from the address you log in with and we will do it. You can also ask us what we hold about you, or to correct it.</p>
<h3>AptiSetu Pass payments (draft: not on sale yet)</h3>
<div class="notice">Draft. AptiSetu Pass is not on sale. This part will be finalised before the first sale.</div>
<p>Payments will be processed by <b>Razorpay</b>. We would receive the order and payment IDs, amount and status, and never your card, UPI or bank details. See Razorpay's privacy policy. Payment records may have to be kept for as long as tax law requires.</p>
<h3>Children</h3><p>The site is meant for students, including school students preparing for CUET (UG). You can use all the practice without an account and without giving us any personal information. If you are under 18, please create an account only with the permission of a parent or guardian.</p>
<h3>Changes and contact</h3><p>We'll update this page if anything changes. Questions? <a href="contact.html">Contact us</a>.</p>
"""), desc=f"Privacy policy for {BRAND}: login is optional; if you log in we store your email, results and optional profile (via Supabase); we don't sell data; no cookies"+("; privacy-friendly visitor counts with GoatCounter (no personal data)" if GC else "")+". Hosted on GitHub Pages; fonts from Google Fonts.")

# ---------- TERMS ----------
page("terms.html","Terms & Disclaimer",info_head("Terms","Terms of use &amp; disclaimer","Please read these before using the site.")+prose(f"""
<h3>Educational use</h3><p><span data-brand>{B}</span> provides practice material for personal, educational use. You may use it freely to prepare for exams. Please don't copy or republish the questions, notes or solutions as your own.</p>
<h3>Original questions</h3><p>All questions, passages and solutions were written by our team. They are not past exam papers and are not taken from any coaching material.</p>
<h3>No guarantee of results</h3><p>Practising here does not guarantee any score, rank, admission or job. The difficulty and format of our questions may differ from the real exams.</p>
<h3>Accuracy</h3><p>We check answers carefully, including automatic checks when the site is built, but mistakes can still happen. The material is provided "as is". Exam patterns, syllabi and marking schemes change, so always confirm details on the official exam website.</p>
<h3>Not affiliated</h3><p><span data-brand>{B}</span> is independent. It is not affiliated with, endorsed by or connected to the National Testing Agency (NTA), the IIMs, IBPS, SBI, SSC, or any other exam body, university or company. All exam and company names belong to their owners and are used only to describe what the practice is for.</p>
<h3>AptiSetu Pass (draft: not on sale yet)</h3><p>When AptiSetu Pass goes on sale, it will be a one-time payment for the period shown at checkout, for one person's use. What it includes will be listed on the <a href="pass.html">Pass page</a> before the first sale; free practice stays free. Today the detailed report, saved history and full-length mocks are all free. Payments are processed by Razorpay. Refunds follow our <a href="refund.html">refund policy (draft)</a>. Accounts that share or resell access may be closed.</p>
<h3>Open Mock</h3><p>The Open Mock is currently <b>unranked practice</b>: there is no leaderboard and no rank. If you are logged in, only your first attempt of each section during the Open Mock window is saved to your account. We may remove results that break these terms.</p>
<h3>External links</h3><p>Some pages link to official websites. We aren't responsible for their content.</p>
<h3>Changes</h3><p>We may update the site and these terms at any time. Questions? <a href="contact.html">Contact us</a>.</p>
"""), desc=f"Terms of use and disclaimer for {BRAND}: educational use, original questions, no guarantee of results, not affiliated with NTA, the IIMs or any exam body.")

# ---------- 404 ----------
page("404.html","Page not found",f"""<section><div class="container" style="max-width:640px;text-align:center;padding:40px 0">
<div style="font-size:3rem">🧭</div><h1>Page not found</h1><p class="muted">This page doesn't exist or has moved.</p>
<div class="cta-row" style="justify-content:center"><a class="btn" href="index.html">Go to home</a><a class="btn btn-ghost" href="practice.html">Start practising</a></div></div></section>""",
 desc=f"Page not found on {BRAND}.", noindex=True, base=True)

# ---------- AFTER 12 / AFTER GRADUATION (shared table engine: assets/js/paths.js) ----------
def paths_page(fn, title, crumb, h1, lead, chip_label, chips, search_hint, reviewed, footnote, desc, data_js):
    chip_html="".join(f'<button type="button" class="a12-chip" data-stream="{c}" aria-pressed="{"true" if c=="ALL" else "false"}">{lbl} <span class="n"></span></button>' for c,lbl in chips)
    page(fn, title, f"""
<link rel="stylesheet" href="assets/css/after12.css?v={_hl.md5(open("assets/css/after12.css","rb").read()).hexdigest()[:8]}">
<div class="page-head"><div class="container"><div class="breadcrumb"><a href="index.html">Home</a> / {crumb}</div><h1 style="font-size:clamp(1.8rem,4vw,2.6rem)">{h1}</h1><p class="muted">{lead}</p></div></div>
<section style="padding-top:16px"><div class="container">
 <div class="card a12-panel">
  <div>
   <span class="a12-lbl" id="a12-stream-lbl">{chip_label}</span>
   <div class="a12-chips" role="group" aria-labelledby="a12-stream-lbl" id="a12-streams">{chip_html}</div>
  </div>
  <div class="a12-controls">
   <div><label class="a12-lbl" for="a12-field">Field</label><select id="a12-field"><option value="">All fields</option></select></div>
   <div><label class="a12-lbl" for="a12-q">Search</label><input id="a12-q" type="search" placeholder="{search_hint}" autocomplete="off"></div>
   <div><label class="a12-lbl" for="a12-sort">Sort by</label><select id="a12-sort"><option value="field">Field</option><option value="az">Course name A to Z</option><option value="short">Shortest first</option><option value="long">Longest first</option></select></div>
  </div>
  <div class="a12-status"><p id="a12-count" aria-live="polite" class="muted"></p><button type="button" class="a12-reset" id="a12-reset">Clear all filters</button></div>
 </div>
 <div class="a12-results" id="a12-results">
  <div class="table-wrap a12-wrap"><table class="a12-table"><caption class="a12-sr">{h1}</caption>
   <thead><tr><th scope="col">Course or path</th><th scope="col">Open to</th><th scope="col">Duration</th><th scope="col">How you get in</th><th scope="col">Where it leads</th></tr></thead>
   <tbody id="a12-rows"></tbody></table></div>
 </div>
 <div class="notice" style="margin-top:20px">Exam names, eligibility rules and seat numbers change every year, and durations here are typical, not fixed. Confirm on the official website of the exam or college before you apply. Last reviewed {reviewed}.</div>
 <p class="muted" style="margin-top:12px;max-width:70ch">{footnote}</p>
</div></section>
""", desc=desc, extra=f'<script src="assets/js/{data_js}"></script><script src="assets/js/paths.js"></script>')

paths_page("after12.html", "After 12: Courses &amp; Careers", "After 12", "After 12: every path in one table",
 'Pick your Class 12 stream, narrow by field, and compare who can apply, how long each path takes, how you get in and where it leads. Already in college? See <a href="after-graduation.html">After Graduation</a>.',
 "Your Class 12 stream", [("ALL","All streams"),("M","Science (PCM)"),("B","Science (PCB)"),("C","Commerce"),("A","Arts")],
 "Try NEET, CLAT, pilot, design", "8 December 2026, checked daily at 11 am IST",
 "UPSC and state civil services start after graduation, so choose any degree you can do well in and begin preparing early.",
 "Every path after Class 12 in one table: engineering, medical, commerce, law, arts, design, defence and more. Filter by your stream and compare entry exams and careers.",
 "after12-data.js")

paths_page("after-graduation.html", "After Graduation: Courses, Exams &amp; Jobs", "After Graduation", "After graduation: every path in one table",
 'Pick your degree, narrow by field, and compare master\'s courses, government exams and jobs: who can apply, how long it takes, how you get in and where it leads. Still in school? See <a href="after12.html">After 12</a>.',
 "Your degree", [("ALL","All degrees"),("E","Engineering"),("S","Science"),("C","Commerce / BBA"),("A","Arts"),("M","Medical &amp; health"),("L","Law")],
 "Try GATE, UPSC, MBA, NET", "21 October 2026",
 "Most government exams have age limits and a fixed number of attempts, and many accept final-year students. Check the official notification early so you don't miss a window.",
 "Every path after graduation in one table: MBA, M.Tech, M.Sc, UPSC, SSC, bank exams, law, medicine, teaching, defence and jobs. Filter by your degree and compare entry exams and careers.",
 "aftergrad-data.js")

exec(open("tools/m3pages.py").read())   # Month 3 pages (before the sitemap)
exec(open("tools/v2pages.py").read())   # v2 pages: tracks, mistakes notebook (before the sitemap)
PAGES.append(("relative-speed.html", True))   # hand-written interactive explainer (not generated here)
# ---------- cleanup, sitemap, robots ----------
for old in ("signup.html",):
    if os.path.exists(old): os.remove(old)
dup=[fns for d,fns in DESCS.items() if len(fns)>1]
assert not dup, ("duplicate meta descriptions", dup)
today=_dt.date.today().isoformat()
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + "".join(f"  <url><loc>{SITE_URL}{'' if fn=='index.html' else fn}</loc><lastmod>{today}</lastmod></url>\n" for fn,ix in PAGES if ix) + "</urlset>\n")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
