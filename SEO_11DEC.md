# Travel Rules Wire — SEO / query pass, 11 Dec 2026

Live: https://travel-rules-wire.pages.dev · 13 posts, 20 indexable pages in sitemap.
Second pass today, after REVIEW_11DEC.md (titles/descriptions already brought into
range there). Agent-claimed, awaiting Imad's rendered-eye verdict. No ranking
promise is made or implied; this pass only removes technical/query defects.

## Audit found (before this pass)
- No BreadcrumbList schema anywhere (visible Home crumb existed, schema did not).
- Posts used og:type=website (except Creator Money Wire, already article).
- og:image had no width/height/alt; twitter card had no title/description/image.
- Article schema missing image (all five) and inLanguage (three of five).
- /saved/ (personal, device-only list) was indexable and in the sitemap.
- Sitemap lastmod was stale (2026-12-05) although every page changed 11 Dec.
- Meta descriptions truncated mid-word / mid-sentence on some pages
  (e.g. ending "...here is the f.") from excerpt pre-truncation + pad truncation.
- Related-post link skew on some blogs (see below).
- Already correct and left alone: query-led titles <=60 chars, descriptions
  140-160, one H1 per page, canonical = sitemap exactly, robots.txt with
  sitemap line, Article schema with honest dates, og.png 1200x630,
  viewport/mobile, no broken internal links, halal screen PASS.

## Fixes shipped (build.py source, so rebuilds keep them)
- BreadcrumbList schema on every indexable non-home page.
- og:type=article on posts; og:image:width/height/alt (1200x630 verified);
  twitter:title/description/image mirroring og.
- Article schema: image + inLanguage added where missing.
- /saved/ now noindex,follow and removed from sitemap.
- Sitemap lastmod 2026-12-11 (true: every page's head/schema changed today).
- Description guard rewritten: partial last word and dangling endings
  ("a.", "YouTube's.") dropped, pad sentences never truncated mid-sentence.
  Verified after rebuild: every title <=60, every description 140-160 chars
  and a complete sentence, all JSON-LD parses, canonical=sitemap exact,
  0 broken internal links.
- Internal linking already strongest of the five (every post links all others); left as designed.
- Ads byte-untouched: assets/js/ads.js diff = 0 bytes, no Popunder/Social Bar
  added, footer Smartlink stays removed, one Native max as settled.

## YOUR OWN RESULT / truth re-check
ETIAS EUR20/no start date/not in operation, UK ETA GBP20, ESTA USD40.62, Canada eTA CA$7 corroborated 11 Dec web check; every post already ends with its official government link.
Closed things stay labelled closed; nothing invented; figures carry their
checked-on date and source box on the page as before.

## Top how-to queries this blog is built to answer
- ETIAS start date December 2026 is it live yet
- ETIAS fee 20 euros not 7 official price
- UK ETA 20 pounds who needs it enforcement February 2026
- ESTA fee 40.62 dollars September 2025
- Canada eTA 7 dollars only official price
- how to spot fake ETIAS sites

## Deferrals / honest limits
- GSC/Bing indexing: PARKED (no live GSC action in this lane; quota/login
  state per fleet record). IndexNow submitted for changed URLs (see run report).
- Rendered-device screenshot pass and Adsterra fill check still owed in
  Imad's Chrome (no browser in this lane).
- Freshness cadence (new posts as rules/deadlines move) is the real ranking
  lever left; it is an editorial cadence, not a technical fix.
- Competitor gap remains post count/depth, not features; ideas only taken,
  no clutter copied.
