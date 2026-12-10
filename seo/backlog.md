# SEO backlog

## Resolved 2026-11-14
The out-of-date copy was merged with main and deployed; `npm run deploy` now refuses copies that are behind GitHub or have uncommitted changes.

## Now
1. ~~Request indexing~~ Done 2026-11-13. URL Inspection showed `/`, `/emi-calculator`, `/emi-calculator/home-loan`, `/habit-tracker`, `/expense-tracker` and `/credit-card-bill-reminder` already **indexed**; the Pages report (0 indexed) was lagging. Recrawl requested for the first 5. The 6th hit the daily quota, but it's indexed anyway.
2. **Owner: deploy** branch `live-site-sync` (www/http redirects, pricing FAQ fixes). After deploying, check that `curl -I http://selfstreak.com/habit-tracker` and `curl -I https://www.selfstreak.com/habit-tracker` both return 301.
3. **First links (authority).** Follow `backlinks.md` (phases 1–3): owned profiles, Peerlist and AlternativeTo, then the 3 roundup pitches in `outreach/2026-11-13-roundups.md`. The owner sends; the copy is drafted.
4. **Ping IndexNow on deploy.** The key file already exists, so add a step after `wrangler deploy` that POSTs the sitemap URLs to api.indexnow.org. This gets Bing, Yandex and the AI search engines that use Bing indexed within days.

## Next
5. **Comparison page: /cred-alternative.** Query: "cred alternative" / "app like cred without sms access". Angle: tracks bills and spends without reading SMS or email. Be fair: CRED pays bills and gives rewards; we don't.
6. **Comparison page: /walnut-alternative.** The same no-SMS angle, plus habits and health in one app.
7. **Free tool: credit card interest calculator** (minimum due vs full payment, for Indian card rates). Close to the credit-card page and blog post; works without signup.
8. **Add a 50/30/20 calculator** to `/blog/50-30-20-budget-rule-india` (enter salary → see three rupee buckets).
9. **Thicken /debt-payoff-planner** (/expense-tracker got a no-SMS section and worked example on 2026-11-14; screenshots still wanted). Was: /expense-tracker (398 words) and /debt-payoff-planner (431 words)** with real product screenshots and one worked example each. The owner needs to supply screenshots.
10. ~~Article: credit card minimum due interest~~ Dropped 2026-11-14: /credit-card-interest-calculator owns this query. Was: **Article: credit card minimum due interest in India.** Show the real cost of paying only the minimum, with RBI-sourced rules. Links to item 7.

## Added 2026-11-14 (habit + money keywords)
- [x] ~~Request indexing for /habit-and-money-tracker and /health-and-finance-tracker~~ Already indexed (URL Inspection, 2026-11-17).
- [ ] /habit-tracker: add an Android app section (direct download from /download) and a "daily routine" section for "habit tracker app for android" and "daily routine habit tracker app".
- [ ] Links for the new pages: list Self Streak on AlternativeTo and Product Hunt as a "habit and money tracker"; pitch roundups of "habit tracker + budget app" lists (see backlinks.md).
- [ ] Article idea: "Money habits that actually stick (and how to track them)" targeting "money habits tracker" / "spending habits tracker", linking to /habit-and-money-tracker.
- [ ] Check positions for the new keyword rows in 3–4 weeks.

## Later
11. **Comparison: Loop Habit Tracker / Streaks alternative**, for Android plus iPhone with money and health in the same app.
12. **`/index.html` returns 307 → /** (Cloudflare's default asset handling). It's harmless, but a 301 would be cleaner.
13. **Add analytics** (for example Cloudflare Web Analytics) so signups can be attributed to landing pages.

## Added 2026-11-13
- [ ] Re-check comparison page facts (CRED, axio, Loop) every 3 months; update AS_OF in scripts/build_compare.py.
- [ ] Re-read bank MITC PDFs every 6 months (scripts/build_compare.py BANKS).
- [ ] Decide on referral reward (7 days now; proposal: 30 days of Plus for both) — seo/traction.md.
- [ ] Publish the Play Store listing using seo/traction.md once the app is approved.
- [ ] Record reels from the local demo account (scripts in seo/traction.md).
- [ ] Run `npm run report` every Monday.

## Added 2026-11-15 (templates and competitor pages)
Shipped: /habit-tracker-template and /budget-template-india (free .xlsx), /blog/habit-tracker-app-vs-excel, /habitify-alternative, /streaks-app-alternative. Search volumes are "unknown" because no keyword tool is connected; Search Console impressions will show which of these to push.
Next, one per autopilot run, highest value first:
- [x] ~~Request indexing for /budget-template-india, /blog/habit-tracker-app-vs-excel, /habitify-alternative, /streaks-app-alternative~~ Done 2026-11-16.
- [ ] Printable PDF version of the habit tracker on /habit-tracker-template ("habit tracker printable", "habit tracker pdf").
- [x] ~~EMI tracker Excel template~~ Shipped 2026-11-16 as /emi-tracker-template.
- [x] ~~Credit card tracker Excel~~ Shipped 2026-11-17 as /credit-card-tracker-template.
- [x] ~~Debt snowball / avalanche spreadsheet~~ Shipped 2026-11-18 as /debt-snowball-spreadsheet.
- [ ] "Notion habit tracker vs app" guide, honest about when Notion is enough ("notion habit tracker template").
- [ ] 30-day challenge tracker template + guide ("30 day challenge tracker", "75 day challenge tracker").
- [ ] Study habit tracker for students guide ("study habit tracker").
- [ ] Hindi versions of the two template pages (/hi/habit-tracker-template, /hi/budget-template-india) with hreflang.
- [ ] Competitor pages only with sourced facts and an "as of" date: HealthifyMe (calories/protein), Money Manager (expenses), Fabulous (habits). Each must say where the competitor is better.
- [ ] Get links to the templates: submit to template roundups and Reddit threads answering "habit tracker excel" questions (draft only, owner posts).

## Added 2026-11-16
- [ ] Weekly run (due 2026-11-20, as the last report is from 13 Nov): /streaks-app-alternative is "Crawled – currently not indexed". Check whether it's thin next to /habitify-alternative and /loop-habit-tracker-alternative, and add unique content or more internal links.
- [x] ~~Link /emi-tracker-template from the 5 /emi-calculator/* loan pages~~ Done 2026-11-19.
- [ ] Hindi version /hi/emi-tracker-template ("emi tracker excel hindi"), next to /hi/emi-calculator.
- [x] ~~Next template: credit card tracker Excel~~ Shipped 2026-11-17.

## Added 2026-11-17
- [x] ~~Request indexing for /credit-card-tracker-template and /emi-tracker-template~~ 2026-11-17: requested for /credit-card-tracker-template ("URL is unknown to Google"); /emi-tracker-template was already indexed. Search Console works on authuser=0: open https://search.google.com/search-console?resource_id=https%3A%2F%2Fselfstreak.com%2F&authuser=0 and use the top search bar (the direct /inspect?id= URL returns a Google 404).
- [ ] Weekly run is due 2026-11-20: page 2 → page 1, /streaks-app-alternative "Crawled – not indexed", AI answer check (ai-prompts.md not checked yet), competitor sitemap diffs, report.
- [x] ~~Next template: debt snowball / avalanche spreadsheet~~ Shipped 2026-11-18 as /debt-snowball-spreadsheet.
- [x] ~~Link /emi-tracker-template and /credit-card-tracker-template from the statement-date blog and the 5 loan pages~~ Done 2026-11-19.
- [ ] Sign-ups per 100 visitors fell to 3.7 (10–17 Nov) from 23.8 the week before, on a much bigger visitor count (82 vs 21). Most views are the homepage; check where the new visitors come from before reading anything into it.

## Added 2026-11-18
- [ ] Weekly run is due 2026-11-20 (unchanged): page 2 → page 1, /streaks-app-alternative "Crawled – not indexed", AI answer check, competitor sitemap diffs, report.
- [ ] Sign-ups are down to 1 in 11–18 Nov (7 the week before) on similar visitors (53 vs 56); 79 of 108 views are the homepage and 101 are direct/internal. Look at the homepage → /app#signup path in the weekly report; analytics (backlog item 13) would show where it drops.
- [x] ~~Link /debt-snowball-spreadsheet from /budget-template-india and /credit-card-interest-calculator~~ Done 2026-11-19.
- [ ] Hindi version /hi/debt-snowball-spreadsheet only if /hi/emi-calculator shows Hindi impressions first.
- [x] ~~Link /emi-tracker-template and /credit-card-tracker-template from the 5 loan pages and the statement-date blog~~ Done 2026-11-19.

## Added 2026-11-19
- [ ] **Weekly run is due tomorrow (2026-11-20)**: page 2 → page 1, /streaks-app-alternative "Crawled – not indexed", AI answer check (ai-prompts.md never checked), competitor sitemap diffs, report.
- [ ] **Sign-ups: 0 in 12–19 Nov** (7 the week before) on 40 visitors; 54 of 82 views are the homepage. Two weeks of decline. In the weekly report, compare the homepage → /app#signup path with the earlier week and ask the owner whether the signup flow changed (app code is off-limits for the autopilot). Analytics (item 13) is still missing.
- [ ] Update context.md "Ship mode" line (still says "PR for review"; AUTOPILOT.md says merge and deploy since 14 Nov).

## Added 2026-11-21 (weekly)
- [x] ~~Weekly run (page 2 → page 1, /streaks-app-alternative, competitor diffs, report)~~ Done 2026-11-21. /streaks-app-alternative is no longer "not indexed".
- [ ] Re-check the bank "billing cycle" queries around 2026-12-05 (Search Console, Performance, filter "billing cycle"). If they're still at 8–20, add a per-bank "billing cycle change" step list, sourced only from each bank's own FAQ or MITC.
- [x] ~~/blog/credit-card-statement-date-vs-due-date: "what is statement date credit card" H1 and first paragraph~~ Shipped 2026-11-23. Re-check position around 2026-12-07.
- [x] ~~Education loan queries at 60–80 on /emi-calculator/education-loan~~ Shipped 2026-11-22: moratorium section, table and 2 FAQs, "with Moratorium" in the title. Re-check positions around 2026-12-06.
- [x] ~~Rupee net worth calculator (free tool, no signup)~~ Shipped 2026-11-24 as /net-worth-calculator.
- [ ] **Owner: sign-ups 0 for 9 days**; daily views fell from 26–60 (10–13 Nov) to 2–13 from 14 Nov. Ask whether launch-week promotion stopped and whether the signup flow changed. Analytics (item 13) still missing.
- [ ] AI answer check still not done: needs an AI SEO Tracker account or a manual check by the owner.
- [x] ~~Update context.md "Ship mode" line~~ Done 2026-11-21.

## Added 2026-11-22
- [ ] /emi-calculator/education-loan: the calculator itself has no moratorium field (Lemonn and WeMakeScholars let you enter course length and interest paid while studying). Add an optional "months before EMIs start" + "pay interest while studying?" input to the education page only, if positions improve after the 22 Nov change.
- [ ] Owner (unchanged): sign-ups 0 for 10 days; 25 views and 21 visitors in 15–22 Nov (185 / 101 the week before). Analytics still missing.
- [x] ~~Next daily item: statement date guide H1~~ Shipped 2026-11-23.

## Added 2026-11-23
- [ ] **Weekly run due 2026-11-28** (last report 21 Nov): page 2 → page 1, indexing, competitor diffs, report.
- [x] ~~Next daily item: rupee net worth calculator~~ Shipped 2026-11-24.
- [ ] Owner (unchanged): sign-ups 0 for 11 days; 23 views and 19 visitors in 16–23 Nov (187 / 103 the week before), 8 of the views from the US. Analytics still missing.

## Added 2026-11-24
- [ ] **Weekly run due 2026-11-28** (last report 21 Nov), unchanged.
- [ ] Next daily item: printable PDF of the habit tracker on /habit-tracker-template ("habit tracker printable", "habit tracker pdf"); or the /habit-tracker-template and /budget-template-india Hindi versions if Hindi impressions show up first.
- [ ] /net-worth-calculator: check it is indexed at the weekly run; check position for "net worth calculator india" around 2026-12-08. If it gets impressions, add a free net worth tracker Excel (12 monthly columns) and link the two.
- [ ] Link /net-worth-calculator from /budget-template-india and /debt-snowball-spreadsheet (body text) on a day those templates change anyway.
- [ ] Owner (unchanged): sign-ups 0 for 12 days; 23 views and 19 visitors in 17–24 Nov (165 / 85 the week before), 9 of the views from the US. 2 views came from Instagram this week. Analytics still missing.

## Added 2026-11-28 (weekly)
- [ ] **Owner: the Android APK download is 404** (https://selfstreak.com/download/SelfStreak.apk, linked from /download). `*.apk` is gitignored, so deploys from a clean clone (every autopilot run) drop it from the Worker's assets. Options: (a) host the APK outside the repo's assets, e.g. an R2 bucket or a GitHub Release, and point /download at it; (b) stop the autopilot deploying until that's done; (c) deploy once from your own copy that has the APK (the next autopilot deploy will remove it again). Until fixed, /download is a dead end for Android users. The autopilot can't fix this: it needs the APK file and a change outside the SEO files.
- [ ] /blog/habit-tracker-app-vs-excel is still "Crawled – currently not indexed" (2 requests: 16 and 21 Nov). Likely overlap with the "Spreadsheet or app?" section of /habit-tracker-template. Fix the cause: either merge it into /habit-tracker-template (301, after flagging; it gets no traffic) or give it what no other page has (a paper vs Excel vs app comparison with real screenshots from the owner). Decide at the next weekly run.
- [ ] https://selfstreak.com/12 is a 404 in Search Console (first seen 20 Nov). Not linked from any page in the repo; probably a mistyped external link. Leave it unless it gets impressions.
- [ ] Re-check /hi/blog/credit-card-statement-date-vs-due-date positions around 2026-12-12 ("credit card me due date kya hota hai", "credit card kitne din me aata hai").
- [x] ~~/emi-calculator/personal-loan~~ Shipped 2026-11-29 (amount tables to ₹25 lakh, loan-for-EMI table, flat vs reducing, 4 FAQs). Was: /emi-calculator/personal-loan has the most impressions of any page (237 in 28 days) at position 48.5, with "personal loan emi calculator" at 46 (45 impressions). Next daily item: read the top 5, then add what they lack (e.g. EMI tables by salary or a "how much loan can I get" section), sourced only from bank pages.
- [ ] Weekly run due 2026-12-05 (with the bank "billing cycle" re-check).
- [ ] Owner (unchanged): 1 sign-up in 21–28 Nov on 13 visitors; analytics still missing.

## Added 2026-11-29
- [ ] Re-check /emi-calculator/personal-loan around 2026-12-13: "personal loan emi calculator" (46 impr. at ~46) and the amount queries ("6 lakh personal loan emi", "3 lakh personal loan emi for 5 years"). If amount queries move to page 1–2, apply the same amount-table + loan-for-EMI pattern to /emi-calculator/home-loan and /emi-calculator/car-loan.
- [ ] Next daily item: printable PDF of the habit tracker on /habit-tracker-template ("habit tracker printable", "habit tracker pdf").
- [ ] Weekly run due 2026-12-05 (with the bank "billing cycle" re-check and the /blog/habit-tracker-app-vs-excel decision).
- [ ] Owner (unchanged): APK download 404; analytics missing; 1 sign-up in 22–29 Nov on 15 visitors.

## Added 2026-11-30
- [x] ~~Printable PDF of the habit tracker~~ Shipped 2026-11-30 on /habit-tracker-template.
- [ ] **/habit-tracker-template and /blog/habit-tracker-app-vs-excel are both "Crawled – currently not indexed"**, and they overlap (both compare a spreadsheet with an app). Weekly run 2026-12-05: re-inspect /habit-tracker-template (indexing requested 30 Nov). If it's still not indexed, merge the blog post into it (301 after flagging; the post gets no traffic) so one page owns "habit tracker excel / printable / app vs excel".
- [ ] Next daily item: /emi-calculator/two-wheeler-loan (92 impressions in 90 days, 0 clicks). Pull its queries and apply the personal-loan amount-table pattern if amount queries show up; otherwise the Notion habit tracker guide or the 30-day challenge tracker.
- [ ] Weekly run due 2026-12-05 (bank "billing cycle" re-check, the habit template/blog merge decision above).
- [ ] Owner (unchanged): APK download 404; analytics missing; 1 sign-up in 23–30 Nov on 14 visitors.

## Added 2026-12-01
- [x] ~~/emi-calculator/two-wheeler-loan~~ Shipped 2026-12-01 (bike/scooty title and H1, on-road price table, loan-for-EMI, flat vs reducing, 4 FAQs). Re-check around 2026-12-15: "two wheeler loan emi calculator" (19 impr.) and the scooty/scooter queries (position 40.2 overall).
- [ ] Small fix for all 5 loan pages: table headers read "1 yrs"; change to "1 yr" on a day the loan pages change anyway.
- [ ] Next daily item: Notion habit tracker guide or the 30-day challenge tracker template (both in the 15 Nov list); or pull /emi-calculator/car-loan and /emi-calculator/home-loan queries and apply the amount-table pattern if amount queries show up.
- [ ] Weekly run due 2026-12-05 (bank "billing cycle" re-check, /habit-tracker-template and /blog/habit-tracker-app-vs-excel merge decision).
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 24 Nov–1 Dec on 13 visitors.

## Added 2026-12-02
- [x] ~~SBI billing cycle page~~ Shipped 2026-12-02 (worked dates table, check/change steps from SBI Card's FAQ). Re-check "sbi credit card billing cycle" (11.6) and "sbi card billing cycle" (16.9) around 2026-12-16.
- [ ] Weekly run 2026-12-05: apply the same pattern to /credit-card-statement-date/hdfc-bank (258 impressions in 3 months, 0 clicks) and /credit-card-statement-date/axis-bank (134): a worked-dates table only where the bank's own MITC states the gap (Axis: due 20 days after billing date; HDFC: billing 4th → due 24th example), plus "how to check" steps only from the bank's own FAQ.
- [ ] /budget-template-india was the most-viewed page this week (11 of 21 views), mostly direct/internal. Check its Search Console queries at the weekly run.
- [ ] Next daily item after that: Notion habit tracker guide or 30-day challenge tracker template (15 Nov list). /emi-calculator/car-loan has 4 impressions in 3 months, so skip the amount-table pattern there for now.
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 25 Nov–2 Dec on 16 visitors.

## Added 2026-12-03
- [x] ~~HDFC billing cycle page~~ Shipped 2026-12-03 (MITC due/grace examples, change channels, dead MITC link replaced). Re-check "hdfc credit card billing cycle" (11.8) and "hdfc credit card statement date" (8.8) around 2026-12-17.
- [ ] **Weekly run 2026-12-05**: /emi-calculator/education-loan impressions fell 94% (Search Console insight, 3 Dec). Pull its queries and positions before/after the 22 Nov moratorium change and decide whether to revert the title change. Also: Axis page (worked-dates table is valid there: the MITC states due = billing date + 20 days); /habit-tracker-template + /blog/habit-tracker-app-vs-excel merge decision; /budget-template-india queries.
- [ ] Update ICICI and Axis source URLs to their new .bank.in addresses (both redirect today: icici.bank.in …/mitc_cc.pdf, icici.bank.in/personal-banking/cards/credit-card/faqs, axis.bank.in …/mitc-credit-cards.pdf), and re-read each before changing a fact.
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 26 Nov–3 Dec on 16 visitors (last sign-up 21–28 Nov).

## Added 2026-12-05 (weekly)
- [x] ~~Axis billing cycle page~~ Shipped 2026-12-05 (worked dates for all 10 MITC billing dates, card-specific dates, 3 FAQs). Re-check "axis bank credit card statement date" (15.5) and "axis credit card billing cycle change" (9.2) around 2026-12-19.
- [x] ~~ICICI billing cycle page~~ Shipped 2026-12-06. Was: **Next daily item: ICICI billing cycle page** (114 impressions in the last 7 days, up from 15; "icici bank credit card billing cycle" 8 at 17.4, "icici credit card statement date" 4 at 16.5). Re-read ICICI's MITC and FAQ at their new icici.bank.in addresses first, update the source URLs, and use the same pattern (h1_name/title_name, examples only as stated, extra FAQs).
- [ ] **/habit-tracker-template is still "Crawled – currently not indexed"** (5 Dec), and so is /blog/habit-tracker-app-vs-excel. A 301 would need a change in src/worker.js, which the autopilot can't make. Next run: set the blog post's canonical to /habit-tracker-template and move its unique paragraphs (paper vs Excel vs app) into the template page, so one page owns the topic. The blog gets no traffic. **Owner:** if you'd rather 301 it, add the redirect in src/worker.js.
- [ ] Competitor sitemap diffs (habitify.me, pocketclear.app, timelybills.app) were skipped this week; do them at the 2026-12-12 weekly run.
- [ ] Monthly run due 2026-12-13 (keyword map rebuilt 13 Nov).
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 28 Nov–5 Dec on 18 visitors.

## Added 2026-12-06
- [ ] Re-check "icici bank credit card billing cycle" (17.4) and "icici credit card statement date" (16.5) around 2026-12-20.
- [ ] **Next daily item:** merge /blog/habit-tracker-app-vs-excel into /habit-tracker-template (canonical to the template page, move the paper vs Excel vs app paragraphs), so one page owns the topic. Both are "Crawled – currently not indexed".
- [ ] Weekly run due 2026-12-12 (competitor sitemap diffs too); monthly keyword map rebuild due 2026-12-13.
- [ ] First chatgpt.com referral appeared this week (1 view); landing page not attributed (analytics still missing).
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 29 Nov–6 Dec on 17 visitors.

## Added 2026-12-07
- [x] ~~Merge /blog/habit-tracker-app-vs-excel into /habit-tracker-template~~ Shipped 2026-12-07 (canonical on the post, 3-way table, research section, 2 FAQs; indexing requested).
- [ ] Weekly run 2026-12-12: re-inspect /habit-tracker-template. If it's indexed, done. If it's still "Crawled – currently not indexed", the page needs links from outside the site (template roundups, see backlinks.md), not more text. **Owner (optional):** a 301 from /blog/habit-tracker-app-vs-excel to /habit-tracker-template in src/worker.js would be cleaner than the canonical.
- [ ] Next daily item: 30-day challenge tracker template or the Notion habit tracker guide (15 Nov list); read the top 5 results first and skip if there's nothing new to add.
- [ ] Weekly run due 2026-12-12 (competitor sitemap diffs, billing-cycle re-checks); monthly keyword map rebuild due 2026-12-13.
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 30 Nov–7 Dec on 16 visitors.

## Added 2026-12-08
- [x] ~~Fifth bank page~~ Shipped 2026-12-08 as /credit-card-statement-date/kotak-mahindra-bank. Check it is indexed at the 2026-12-12 weekly run; check "kotak credit card billing cycle" positions around 2026-12-22.
- [ ] Next daily items, by Search Console data: (a) card-specific billing dates that already get impressions at 40–70: Flipkart Axis (about 15 impressions across 6 queries), BPCL SBI, Axis My Zone, Axis Neo RuPay, SBI Elite. Add a card row or FAQ only where the bank's own page states the date; (b) "how to change billing cycle" queries (about 55 impressions across HDFC, SBI, ICICI and Axis at 22–57): give each bank page's change section numbered steps and put "change" in an H2, from the bank's own FAQ only; (c) more bank pages on the same pattern (IDFC FIRST, IndusInd, RBL, Amex), one per run, each from the bank's MITC.
- [ ] /blog/credit-card-statement-date-vs-due-date: 426 impressions at 64.4, and "what is statement date credit card" went from 66.8 to 69.3 after the 23 Nov H1 change. At the weekly run, read the top 5 for that query and decide whether the page needs a different format (a short definition page with a dated example and a diagram) or links from outside.
- [ ] The 30-day challenge tracker and Notion guide stay in the queue but below the items above: no habit-template query has impressions yet.
- [ ] /walnut-alternative took 67 s on one request during the health check (0.3 s on retries). If it repeats, tell the owner (Worker or asset cold start, not an SEO file).
- [ ] Weekly run due 2026-12-12 (competitor sitemap diffs, billing-cycle re-checks, /habit-tracker-template re-inspect); monthly keyword map rebuild due 2026-12-13.
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 1–8 Dec on 16 visitors.

## Added 2026-12-09
- [x] ~~IDFC FIRST billing cycle page~~ Shipped 2026-12-09. Check it is indexed at the 2026-12-12 weekly run; check "idfc credit card billing cycle" positions around 2026-12-23. If IDFC publishes the 20th-of-month statement date for Millennia/Wealth/SWYP on its own site, add it with that source.
- [ ] Next daily items: (c) next bank page on the same pattern: IndusInd, then RBL, then Amex, one per run, each from the bank's own MITC; (a) card-specific billing dates with impressions (Flipkart Axis, BPCL SBI, Axis My Zone, Axis Neo RuPay, SBI Elite) only where the bank's page states them; (b) numbered change steps only where a bank FAQ gives steps (every bank page already has a "How to change" H2).
- [ ] Weekly run due 2026-12-12 (competitor sitemap diffs, billing-cycle re-checks, /habit-tracker-template re-inspect); monthly keyword map rebuild due 2026-12-13.
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 2–9 Dec on 15 visitors.

## Added 2026-12-10
- [x] ~~RBL Bank billing cycle page~~ Shipped 2026-12-10. Request indexing at the next run that can reach Search Console; check "rbl credit card billing cycle" positions around 2026-12-24.
- [ ] **Owner: pick the Chrome browser for the autopilot.** Two browsers are connected to Claude in Chrome ("adityas MacBook Air" and "Browser 2"), so unattended runs can't open Search Console. Disconnect the one you don't use, or select the right one once in an interactive session. Until then, Search Console indexing requests and query data are skipped.
- [ ] Next daily item: IndusInd billing cycle page (indusind.com was unreachable from this Mac on 10 Dec; retry), then Amex; then card-specific billing dates with impressions (Flipkart Axis, BPCL SBI, Axis My Zone, Axis Neo RuPay, SBI Elite) only where the bank states them.
- [ ] 22 of 44 views in 3–10 Dec came from the Netherlands on desktop, probably a bot or uptime monitor. If it continues, ask the owner whether the report should filter it out (scripts/weekly-report.mjs is a script, not app code, but changing what is counted is the owner's call).
- [ ] Weekly run due 2026-12-12 (competitor sitemap diffs, billing-cycle re-checks, /habit-tracker-template re-inspect, IDFC and RBL indexing); monthly keyword map rebuild due 2026-12-13.
- [ ] Owner (unchanged): APK download 404; analytics missing; 0 sign-ups in 3–10 Dec on 19 visitors.
