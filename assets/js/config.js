// ===== Site configuration: the single source of truth =====
// tools/build_pages.py reads the quoted values below at build time, so after
// editing them run: python3 tools/build_pages.py
// Keep each value on one line as KEY: "value". Leave a value "" to hide that feature.
window.SITE = {
  BRAND: "AptiSetu",
  TAGLINE: "Aptitude se Selection tak ka Setu",
  SITE_URL: "https://aptisetu.com/",                         // must end with "/"; change for a custom domain
  EMAIL: "edumaths360@gmail.com",                               // public contact address
  GOOGLE_FORM_URL: "",                                                  // optional feedback form link; "" hides the Feedback form button and keeps error reports on email
  GOATCOUNTER: "aptisetu",                                              // GoatCounter site code only (e.g. "aptisetu"); "" = no analytics script
  // Login (Supabase email magic link). Paste your project's values from Supabase > Project Settings > API.
  // While these are placeholders, login shows "Login not configured yet". The anon key is public by design; RLS protects data.
  SUPABASE_URL: "https://vicrsndyxrvbdfuotmqi.supabase.co",                            // e.g. https://abcdefgh.supabase.co
  SUPABASE_ANON_KEY: "sb_publishable_iGFBgu4rLg1cr80-e9aVGw_ThxWux3Z",
  // Google login button on login.html: "on" only after enabling Google in Supabase > Authentication > Providers.
  GOOGLE_LOGIN: "off",
  // AptiSetu Pass (Razorpay). Keep "off" until the price is confirmed. While off, no payment UI or Razorpay script
  // is loaded and every feature stays free. The real price is charged by the server (PASS_PRICE_PAISE secret);
  // PASS_PRICE here is only the label shown on the button and must match it.
  PAYMENTS_ENABLED: "off",
  PASS_PRICE: "",
  // Public social profiles (footer icons, homepage / results join CTAs, JSON-LD sameAs). Leave "" to hide that link.
  TELEGRAM: "https://t.me/aptisetu",
  WHATSAPP: "https://whatsapp.com/channel/0029VbDp9l12ER6pnIeDNn2m",
  YOUTUBE: "https://www.youtube.com/@AptiSetu",
  INSTAGRAM: "https://www.instagram.com/edumaths360/",
  FACEBOOK: "https://www.facebook.com/profile.php?id=61595058503614",
  YEAR: new Date().getFullYear()
};
