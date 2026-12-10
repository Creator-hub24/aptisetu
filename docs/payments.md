# AptiSetu Pass: how the payment code works (and how to switch it on)

**Status on 10 December 2026: switched off.** Nothing on the website can take money today. This page explains
what code exists, what it does, and the exact steps to turn it on later. The code is kept on purpose (decision:
"keep it, write the details first"). Nothing in this document changes the code.

> I could not look inside the live Supabase project from the repository, so "is the Edge Function deployed?" and
> "which secrets are set?" are things to **check in the Supabase dashboard** (Edge Functions and Secrets pages).
> Everything below about the code is read from the files in this repository.

## 1. What it is

*AptiSetu Pass* is a planned paid plan (one payment, valid for a period, one person). The idea is to charge for
extras such as the detailed report, saved history across devices and full-length mocks. Payments use
**Razorpay** (an Indian payment company). The page [pass.html](../pass.html) says "Coming soon, not on sale yet".
The Pass section of the terms and the [refund policy](../refund.html) are marked *draft*. `pass.html` and
`refund.html` are `noindex` and not in the sitemap.

## 2. Which files

| Part | File | What it does |
|------|------|--------------|
| Settings | `assets/js/config.js` | `PAYMENTS_ENABLED` ("off") and `PASS_PRICE` (the label on the button) |
| Page | `pass.html` (made by `tools/m3pages.py`) and `assets/js/pass-page.js` | Shows the Pass page. The buy button appears only when payments are on |
| Browser logic | `assets/js/account.js` | `buyPass()` opens the Razorpay window; `hasPass()` / `gate()` lock features when payments are on |
| My account | `assets/js/account-page.js` | Shows Pass status and gates "Saved history" |
| Server function 1 | `supabase/functions/create-order/index.ts` | Creates a Razorpay order at the server's price |
| Server function 2 | `supabase/functions/verify-payment/index.ts` | Checks the payment after checkout, then activates the Pass |
| Server function 3 | `supabase/functions/razorpay-webhook/index.ts` | Razorpay calls this to confirm payments, failures and refunds |
| Helpers | `supabase/functions/_shared/razorpay.ts` (+ `razorpay_test.ts`) | Signature checks, price, key checks, "mark paid once" |
| Database | `supabase/migrations/20261028000002_…`, `…03_pass_gating.sql`, `…30000006_…` | `passes` table, `has_pass()`, `pass_ok()`, `app_settings` |
| Deploy | `tools/deploy_supabase.sh`, `tools/set_supabase_config.py` | One-time setup scripts (not run by CI) |
| Policies | `terms.html`, `refund.html` (`tools/pages_info.py`, `tools/m3pages.py`) | Draft wording |

## 3. How it is switched off (three separate locks)

1. **Website lock:** `PAYMENTS_ENABLED: "off"` in `assets/js/config.js`. While off, the page loads no Razorpay script,
   shows no buy button, the Content Security Policy does not allow Razorpay, and `buyPass()` refuses
   ("not on sale yet"). Every feature stays open.
2. **Database lock:** the setting `pass_gating` in the Supabase table `app_settings` is `false`. While `false`,
   `pass_ok()` says yes to everybody, so reading saved history is not restricted.
3. **Server lock:** the Edge Function secret `APTISETU_PAYMENTS_ENABLED` must be `true`. Otherwise `create-order`
   answers "AptiSetu Pass is not on sale yet" (HTTP 503) even if someone calls it directly.

There is also a **live-money lock**: if the Razorpay key starts with `rzp_live_`, the functions refuse to work
unless `APTISETU_ALLOW_LIVE_PAYMENTS` is `true`. So you can test with `rzp_test_` keys first, safely.

## 4. What data goes where

- **In the browser:** the person logs in (Supabase email link). On "Get AptiSetu Pass" the browser asks
  `create-order` for an order, then opens Razorpay's own payment window. **Card, UPI and bank details are typed
  only into Razorpay's window.** AptiSetu never sees or stores them. The login email is passed to Razorpay to
  pre-fill the form.
- **`create-order`** (needs login): checks the person has no active Pass, creates an order at Razorpay for the
  price set **on the server** (the browser cannot choose the price), and saves a `passes` row with status `created`.
  The order note holds the user id and plan, and the receipt holds the first 8 characters of the user id.
- **`verify-payment`** (needs login): checks Razorpay's signature, asks Razorpay to confirm the payment (right order,
  right amount, status paid), then sets the `passes` row to `paid` with an end date (365 days by default).
- **`razorpay-webhook`** (called by Razorpay, no login): checks Razorpay's signature on the raw message, then marks
  paid (only if the amount matches), `failed`, or `refunded` (the Pass ends at once). Repeats do nothing.
- **Stored in Supabase (`public.passes`)**: user id, plan, amount in paise, currency, Razorpay order id, Razorpay
  payment id, status (`created`, `paid`, `failed`, `refunded`), `valid_until`, `live_mode`, timestamps.
  Users can only **read their own** rows; only the server functions can write them.
- **Functions in the database:** `has_pass()` (does the logged-in person have a valid paid Pass?) and `pass_ok()`
  (true if gating is off, otherwise `has_pass()`). Both look only at the person who is logged in.

## 5. Keys and settings it needs (names only, no values)

Set as **Supabase Edge Function secrets** (each name starts with `APTISETU_` because the Supabase project is shared
with another app):

| Secret | Meaning |
|--------|---------|
| `APTISETU_RAZORPAY_KEY_ID` | Razorpay key id (`rzp_test_…` first, `rzp_live_…` later) |
| `APTISETU_RAZORPAY_KEY_SECRET` | Razorpay key secret |
| `APTISETU_RAZORPAY_WEBHOOK_SECRET` | The secret you type when creating the webhook in Razorpay |
| `APTISETU_PASS_PRICE_PAISE` | Price in paise (29900 = ₹299) |
| `APTISETU_PAYMENTS_ENABLED` | `true` to allow `create-order` |
| `APTISETU_ALLOW_LIVE_PAYMENTS` | `true` only when you are ready for real money |
| `APTISETU_PASS_VALID_DAYS` (optional) | Pass length, default 365 |
| `APTISETU_PASS_PLAN_ID` (optional) | Plan name, default `pass-cat-2027` |
| `APTISETU_SITE_ORIGINS` (optional) | Allowed website addresses, default `https://aptisetu.com,https://www.aptisetu.com` |

Supabase gives the functions `SUPABASE_URL`, `SUPABASE_ANON_KEY` and `SUPABASE_SERVICE_ROLE_KEY` itself.

In the repository only these may appear: the public Supabase anon key and the price **label** `PASS_PRICE`.
**Never put a Razorpay key, webhook secret or the service-role key in the repository.**

## 6. Security notes

- The price comes from the server, never from the browser.
- Two independent signature checks (checkout HMAC and webhook HMAC), using constant-time comparison.
- The amount and order are re-checked with Razorpay before a Pass is activated.
- "Mark as paid" is safe to repeat (idempotent), so a payment is never counted twice.
- Users cannot write to `passes` (no insert/update rights for browsers).
- Secrets are read only from the function environment; errors log the secret's **name**, never its value.
- Live keys are blocked unless `APTISETU_ALLOW_LIVE_PAYMENTS=true`.
- CORS only allows the AptiSetu website addresses.
- **Known catch:** `razorpay-webhook` is deployed without a login check (Razorpay cannot log in); its safety
  is the signature check, so the webhook secret must be strong and private.
- The page's strict Content Security Policy only allows Razorpay's script and frame **after** payments are turned on
  and the site is rebuilt.

## 7. Before you turn it on: things to decide

1. **Price and plan.** Decide the price (the build accepts a 3-digit rupee price, e.g. 299) and what is included.
2. **The "5 free full-length mocks" wording.** With payments on, the code locks "Full-length mocks" (`exam.js` calls
   `Account.gate(...)` for `mock-*` packs) and "Saved history" behind the Pass. That would make wording such as
   "5 free full-length mocks" on the CAT and FAQ pages false. Either change the wording first, or change what the
   Pass locks.
3. **Policies.** `terms.html` and `refund.html` are drafts ("will be finalised and dated before the first sale").
   Finalise them (and check the 7-day refund promise is something you will keep).
4. **Razorpay account.** KYC and bank details done; a webhook created.
5. **Backups** are running (see `docs/backup.md`, once merged) because `passes` becomes real customer data.

## 8. Exact steps to turn it on later

Always test with **test keys** first.

1. **Razorpay Dashboard (test mode):** Settings → API Keys → Generate Test Key. Note the key id and secret.
2. **Razorpay Dashboard → Settings → Webhooks → Add new webhook.** URL:
   `https://vicrsndyxrvbdfuotmqi.supabase.co/functions/v1/razorpay-webhook`. Pick a long random secret. Tick events
   `payment.captured`, `order.paid`, `payment.failed`, `refund.processed`.
3. **Supabase Dashboard → Edge Functions → Secrets** (or the deploy script `tools/deploy_supabase.sh`, which reads them
   from your own computer's environment and never prints them). Add the secrets in section 5 with
   `APTISETU_PAYMENTS_ENABLED=true` and `APTISETU_ALLOW_LIVE_PAYMENTS` unset or `false`.
4. **Deploy the three functions** (`create-order`, `verify-payment` with login required; `razorpay-webhook` with
   `--no-verify-jwt`). The script `bash tools/deploy_supabase.sh` does this. Check each shows as deployed.
5. **Make sure the SQL files are applied** (see `supabase/README.md`). Do not run old files out of order.
6. **Website:** in `assets/js/config.js` set `PAYMENTS_ENABLED: "on"` and `PASS_PRICE: "299"` (same rupees as the
   server price). Run `python3 tools/build_pages.py` and `python3 tools/check_site.py`. Open a pull request. The
   build refuses to continue if the price is missing.
7. **Test in test mode** with a Razorpay test card/UPI: log in, buy, see "Pass active" on My account, and check
   the `passes` row says `paid`. Test a failed payment and a refund from the Razorpay dashboard.
8. **Turn on gating** only when you really want features locked, in the Supabase SQL Editor:
   `update public.app_settings set value = 'true' where key = 'pass_gating';`
   (To undo: set it back to `'false'`.)
9. **Go live:** replace the test keys with live keys in the Supabase secrets, set `APTISETU_ALLOW_LIVE_PAYMENTS=true`,
   create a live webhook with its own secret, then make one small real payment and refund it yourself.
10. **Switch off in an emergency:** set `APTISETU_PAYMENTS_ENABLED=false` (stops new orders at once), and/or set
    `PAYMENTS_ENABLED: "off"` and rebuild.

## 9. Tests that already exist

- `deno test supabase/functions/_shared/razorpay_test.ts` (signature and key checks).
- `node tests/supabase/sql.test.mjs` (Pass rules in an in-memory database).
- `node tests/month3.js` (pass, account and refund pages load without errors).
