# AEO experiments

Small, repeatable experiments on a real B2B SaaS site (field service software,
NL/DE/EN/PT). Most start from an idea in a LinkedIn post or study. The point
is to test whether the idea holds on our own data before it changes the
content plan.

Each file records the method and the general conclusion. Absolute site
numbers are left out on purpose. Run the method on your own data.

| # | Experiment | Status | Source of the idea |
|---|---|---|---|
| 01 | [AI clicks per content type](01-ai-clicks-by-content-type.md) | done, Dec 2026 | Chris Long: Claude + Search Console API |
| 02 | [Content blueprint from AI answers (zero-visibility prompts)](02-blueprint-from-ai-answers.md) | done on 3 prompts, Dec 2026 | Chris Long: read AI Overviews, copy their outline |
| 03 | [GSC regex filters for AI-style and buyer queries (NL/DE/PT)](03-gsc-regex-ai-buyer-queries.md) | done, Dec 2026 | Muhammad Saleem Ahrar: 20 regex filters for AI search buyers |
| 04 | ["Best X" listicles + personal LinkedIn](04-best-x-listicles.md) | planned | Meltwater study via LinkedIn for Marketing |

## Template for a new experiment

```markdown
# NN. Title
- Idea / source:
- Hypothesis:  (what would we expect to see if the idea is true for us?)
- Method:      (data, period, filters, scripts; enough to re-run it)
- Control:     (what does NOT change, to compare against)
- Result:      (general conclusion, no confidential numbers)
- What we changed because of it:
- Re-run:      (when, and what would change our mind)
```

Ground rules:
- Measure against a control. AI visibility moves ±15 points week to week, so
  compare 4-week averages, never one week against another.
- Check prompt fit before editing a page. Experiment 02 explains why.
- Don't claim features the product doesn't have to match an AI answer.
