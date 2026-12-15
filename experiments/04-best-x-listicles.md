# 04. "Best X" listicles + LinkedIn from personal profiles

- **Status:** planned. The first list was published in Dec 2026; the first
  measurement is due in Jan 2027.
- **Idea / source:** LinkedIn for Marketing on a Meltwater study of 9.5M AI
  citations:
  https://www.linkedin.com/business/marketing/blog/ai-search/new-meltwater-research-shares-5-insights-from-9-million-citations
  - Lists that rank tools or vendors make up **54%** of the most-cited
    content.
  - According to the comments on the post, ~75% of LinkedIn citations come
    from **personal profiles**, not company pages. This figure is not from
    the study itself.
- **Hypotheses:**
  1. A "best [category] software [year]" list on our own blog gets cited
     for "best X" prompts where our product pages don't.
  2. AEO topics posted from employees' personal LinkedIn profiles get cited
     more than the same posts from the company page.

## Method
1. **List audit.** Which "best X" lists do we need? Use the "best tool"
   regex (experiment 03, filter 5) to find "best X" queries per category,
   industry and language.
2. **Format.** Follow `docs/evidence.md`:
   - a comparison table near the top (TABLE);
   - named products with what each is best for (ENTITY);
   - who each option is and isn't for, plus how to choose (Study 6,
     DECISION-CONTENT);
   - an honest position for our own product, and a visible updated date
     (FRESH).
3. **Measure the first list** against its target queries in GSC (same
   filter) and the matching AI-tracker prompts, against control prompts,
   4 weeks after publishing.
4. **Personal profiles.** Post the same AEO topic from 1–2 personal
   profiles and from the company page. Track which posts AI answers cite
   (`scripts/citation_tally.py`).

## Result
Not measured yet.

## Re-run / decide
- If the first list moves its "best X" queries and prompts more than the
  control does, roll the format out to other categories and languages.
- If it doesn't, check discoverability first (experiment 01: is it found
  at all?) before dropping the format.
