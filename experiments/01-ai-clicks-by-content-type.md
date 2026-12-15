# 01. AI clicks per content type

- **Idea / source:** Chris Long (LinkedIn, Dec 2026) used Claude with the
  Search Console API to see which content types earn the most clicks from
  Google's AI features. On his sites the order was:
  1. templates
  2. customer stories
  3. original research
  4. comparisons
- **Hypothesis:** the same order holds for a B2B SaaS site in field service,
  so the content calendar should shift towards those types.

## Method
1. Pull pages for the last ~6 months twice, with the same filters (web
   search, same property):
   - **AI:** Search Console → Performance → *Search generative AI features*
     → export, or the API with `scope: generativeAi`, `dimensions: [page]`.
   - **All:** the standard Performance report, pages.
2. Classic = all − AI. GSC counts AI clicks inside the standard report.
3. Classify every URL into a content type with URL rules: feature page,
   brand/navigation, knowledge base, template/lead magnet, industry page,
   blog/explainer, customer story, comparison/alternative, benchmark/own data.
4. Per type, compute:
   - pages with any AI impressions
   - AI clicks and share
   - AI CTR vs classic CTR
   - **AI clicks per page**
5. Drill into the small types page by page. A type with very few pages is
   often carried by one URL.

```bash
python scripts/ai_clicks_by_content_type.py --ai ai_pages.csv --all all_pages.csv
python scripts/ai_clicks_by_content_type.py --ai ai.csv --all all.csv --rules my_rules.json --detail template
```

Tune the URL rules (`--rules`, a JSON list of `[type, regex]`) to your site
first; the defaults are generic.

## Result (general)
- **Templates/lead magnets had the best return per page** and a high AI
  CTR. But one template carried most of it, and the translated templates
  were almost invisible, in classic search as well as AI.
- **The knowledge base had the highest AI CTR overall** with many pages, so
  help-centre URLs and redirects matter for AI traffic.
- **Feature pages brought the most AI clicks in total** (volume), with a
  low CTR.
- **Original research/benchmark pages earned nothing**, but they also had
  almost no impressions in classic search. They were **not found**, which
  is different from *not working*.
- **Comparison pages and explainer blogs were weak.** That is the opposite
  of Chris Long's result.

## Lessons
- Rank types by **AI clicks per page with AI impressions**, not by total
  clicks. Totals are dominated by the types you have the most of.
- A low score with low impressions in the *classic* report too means
  discoverability (internal links, indexing), not format.
- Someone else's content-type ranking doesn't transfer. Run it on your own
  site.

## What we changed
Input for the next quarter's content calendar:
- more templates in the main language;
- make the benchmark pages findable (links, indexing) before writing more
  comparison and explainer blogs.

## Re-run
After the next blog measurements. Re-run the classification whenever URL
structures change.
