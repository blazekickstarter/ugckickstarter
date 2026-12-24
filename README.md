# UGC Kickstarter website

Static site (plain HTML, CSS and JS, no build step needed to host it) for **www.ugckickstarter.com**.

- Pages: Home, The program, Meet Blaze, Results, How it works, FAQ, Contact, plus Terms, Privacy, Cookie Policy, Earnings Disclaimer, Meta Disclaimer.
- Booking button goes to `https://ugckickstarter.com/book-a-call` (the Maxed form). "Watch the free training" goes to `https://use.ugckickstarter.com/start`.
- The root domain `ugckickstarter.com` is NOT touched by this repo. Only `www` points here.

## Edit content
Pages are generated from `tools/common.py` (shared header, footer, FAQ, proof captions, reviews), `tools/build.py` (pages) and `tools/legal.py` (legal pages).
After editing, run `python3 tools/build.py` and commit the regenerated `.html` files.

## Before launch (required)
1. Fill every yellow `[PLACEHOLDER]` in the legal pages and the footer: company name, address, contact email, governing law, minimum age, refund policy, retention periods, payment provider, analytics tool.
2. Have a lawyer review Terms, Privacy, Cookie Policy and the Earnings Disclaimer. They are drafts.
3. Set `SHOW_DRAFT_BAR = False` in `tools/common.py` and rebuild.
4. Meta Pixel: paste the Pixel ID into `META_PIXEL_ID` in `assets/site.js`. It only loads after a visitor accepts marketing cookies.

## Deploy: GitHub Pages + Namecheap
1. Push this repo to GitHub, then Settings > Pages > Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
2. The `CNAME` file already contains `www.ugckickstarter.com`. In Pages settings, confirm the custom domain and tick "Enforce HTTPS" once the certificate is ready.
3. Namecheap > Domain List > Manage > Advanced DNS. Add ONE record:
   - Type `CNAME`, Host `www`, Value `<your-github-username>.github.io`, TTL Automatic.
   - Do not change the existing `@` (root) records, they serve the booking funnel.
4. Wait for DNS (usually minutes, up to a few hours), then open https://www.ugckickstarter.com.
5. Optional: redirect root to www only if the booking funnel no longer lives on the root domain.

## Proof images
`img/proof/` holds optimized copies of the student screenshots from the shared Drive folder. Captions live in `tools/common.py` (`PROOF`). Remove any screenshot a student does not want shown.
