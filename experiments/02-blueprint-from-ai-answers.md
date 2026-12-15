# 02. Content blueprint from AI answers (zero-visibility prompts)

- **Idea / source:** Chris Long (LinkedIn, Dec 2026). AI answers repeat the
  same points for a topic. Read several AI Overviews/AI Mode answers, take
  the recurring outline, and make sure your page covers it. That page is then
  more likely to be included.
- **Hypothesis:** for prompts where we have 0% visibility, the gap is
  missing *content points*, and covering them raises visibility.

## Method
1. Pick a tracked prompt where the brand is at or near 0% (we use HubSpot
   AEO prompt tracking; any tracker that stores the full answers works).
2. Read **3–5 full answers** from different engines (Google AI Overview,
   AI Mode, ChatGPT, Gemini, Claude).
3. List the **recurring points**: definitions, steps, criteria and the
   tools/brands named. Keep the points that appear in ≥3 of 5 answers.
4. **Prompt-fit check (added after the first run):** does the product
   actually do each recurring point? Verify against the product
   documentation, not marketing copy.
   - If the answers read the prompt as a different category, don't edit the
     page; replace the prompt.
   - If a point isn't supported, leave it out. Never claim it.
5. Compare the points that pass with the target page. Add the missing ones
   as answer-first sections or FAQs, with entity-rich wording (see
   `docs/evidence.md`).
6. Log the change. Measure against control prompts after 4 weeks.

## Result (general, 3 prompts)
- **Prompt 1 (equipment management) failed the prompt-fit check.** Every
  engine read it as *software for rental companies* and named rental
  software. Matching the outline would have meant claiming features the
  product doesn't have. We replaced the prompt instead of editing the page.
- **Prompt 2 (inspections) was a real gap, but not mainly a content gap.**
  ChatGPT and Claude already cited the page; Google AIO and Gemini never
  did. The page had almost no Google impressions. Its only inbound link
  was the sitemap, and it rendered with the wrong language setting (`lang`
  and menu in English). We fixed those first, then added the supported
  recurring points (standards per inspection type, route planning, branded
  PDF reports, accounting integration) and 2 FAQs.
- **Prompt 3 (combining planning, hours and invoicing) was a content gap.**
  The recurring points were what staff see, planning ↔ hours, approval and
  hours → invoice lines. We added a 5-step section and FAQs to the
  comparison blog. We also corrected claims there that didn't match the
  product.
- Side finding: a site-wide audit found more pages without a language
  setting; they were fixed.

## Lessons
- A 0% prompt is often a **prompt problem or a discoverability problem**,
  not a content problem. Check prompt fit, impressions and internal links
  before rewriting.
- The recurring outline is a useful checklist, but only for points the
  product really supports.

## Re-run
Measure the edited pages against control prompts 4 weeks after publishing.
Apply the method (with the prompt-fit check) to every new 0% prompt.
