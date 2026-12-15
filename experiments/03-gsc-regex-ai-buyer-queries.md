# 03. GSC regex filters for AI-style and buyer queries (NL/DE/PT)

- **Idea / source:** Muhammad Saleem Ahrar (LinkedIn, Dec 2026), "20 regex
  filters for AI search buyers". They are Search Console filters that pull
  conversational, AI-style questions and buying-intent queries out of the
  query report.
- **Hypothesis:** the English filters translate to Dutch, German and
  Portuguese. In each language they surface queries where a page already
  ranks but doesn't answer the question literally.

## Method
1. Search Console → Performance → Search results → New → Query →
   **Custom (regex)**.
2. Start with filters **1 (long questions), 5 (best tool) and 6
   (alternative)**. These map best onto the prompts that AI trackers use.
3. Sort by impressions. Look at **positions 5–20 with a low CTR**, and at
   long questions with a good position and zero clicks.
4. Map each query to one page. Give that page an answer-first paragraph
   or a question heading that uses the query's own wording.
5. Measure the same filter in GSC 4 weeks after the change, and the
   matching AI-tracker prompts against a control group.

Search Console regex notes:
- GSC uses **RE2**, so there is no lookahead. For "price but not free",
  add a second filter "Doesn't match regex" on `free|gratis|kostenlos|grátis`.
- `(?i)` makes a filter case-insensitive.
- `\b` only works next to ASCII letters. Words that start or end with
  ä/ö/ü or an accented letter must sit outside the `\b(...)` group or be
  left out. Examples are "ähnlich wie" in DE, and "é" or "há" in PT.
- The `\|` in the tables below is markdown escaping. Paste the regex
  into GSC with a plain `|`.
- Replace `yourbrand` in filter 20 with your own brand name. Filter 12
  (industry/role) and 15 (integrations) list our verticals and accounting
  tools; swap in your own.

## Filter sets

### EN (original)

| # | Filter | Regex |
|---|---|---|
| 1 | Long questions (8+ words) | `^(?:\S+\s+){7,}\S+$` |
| 2 | Command form | `(?i)^(give me\|show me\|help me\|find me\|recommend\|suggest\|list\|compare\|explain)\b` |
| 3 | Starts with a question word | `(?i)^(who\|what\|why\|which\|how\|can\|does\|is\|should)\b` |
| 4 | Need + context | `(?i)\b(i need\|we need\|looking for\|for my\|for our)\b` |
| 5 | Asks for a tool recommendation | `(?i)\b(best\|top\|recommended\|leading)\b.*\b(software\|tools?\|platforms?\|apps?\|solutions?)\b` |
| 6 | Alternative / switching | `(?i)\b(alternatives?\|competitors?\|similar to\|instead of\|switch from\|replace)\b` |
| 7 | Comparison | `(?i)\b(vs\.?\|versus\|compared to\|comparison\|difference between)\b` |
| 8 | Price (add an exclude filter for 'free') | `(?i)\b(pricing\|price\|cost\|plans?\|subscription\|per (user\|seat\|month)\|quote)\b` |
| 9 | Ready to buy | `(?i)\b(buy\|purchase\|demo\|trial\|sign ?up\|get started\|contact sales\|book a call)\b` |
| 10 | Reviews and experiences | `(?i)\b(reviews?\|ratings?\|legit\|worth it\|pros and cons\|g2\|capterra\|reddit)\b` |
| 11 | Company size | `(?i)\bfor (small business(es)?\|startups?\|agencies\|enterprises?\|teams\|smbs?)\b` |
| 12 | Industry or role | `(?i)\bfor (marketers\|founders\|developers\|recruiters\|sales teams\|managers\|cfos)\b` |
| 13 | How-to + problem | `(?i)\b(how to\|how do i\|ways to)\b.*\b(automate\|track\|reduce\|increase\|manage\|scale)\b` |
| 14 | Pain / wants to switch | `(?i)\b(too expensive\|not working\|issues with\|problems with\|limitations\|cancel)\b` |
| 15 | Integrations | `(?i)\b(integrations?\|integrates? with\|connects? (to\|with)\|works with\|syncs? with\|api)\b` |
| 16 | Security and privacy | `(?i)\b(soc ?2\|gdpr\|hipaa\|iso ?27001\|sso\|saml\|data privacy\|compliance)\b` |
| 17 | Rollout and bigger teams | `(?i)\b(enterprise\|team plan\|seats?\|multi[- ]?user\|procurement\|implementation\|onboarding)\b` |
| 18 | Looking for current info | `(?i)\b(latest\|new\|updated\|this year\|2026\|2027)\b` |
| 19 | Templates and tools | `(?i)\b(templates?\|checklist\|examples?\|framework\|calculator\|playbook)\b` |
| 20 | Brand + question | `(?i)\byourbrand\b.*\b(what\|how\|is\|does\|pricing\|reviews?\|vs\|alternatives?)\b` |

### NL

| # | Filter | Regex |
|---|---|---|
| 1 | Long questions (8+ words) | `^(?:\S+\s+){7,}\S+$` |
| 2 | Command form | `(?i)^(geef\|toon\|laat zien\|help\|zoek\|vind\|adviseer\|raad aan\|noem\|vergelijk\|leg uit\|wat zijn de)\b` |
| 3 | Starts with a question word | `(?i)^(wie\|wat\|waarom\|welke\|hoe\|kan\|kun\|is\|zijn\|moet\|wanneer\|waar)\b` |
| 4 | Need + context | `(?i)\b(ik zoek\|we zoeken\|wij zoeken\|op zoek naar\|nodig\|voor mijn\|voor ons\|voor onze)\b` |
| 5 | Asks for a tool recommendation | `(?i)\b(beste\|top\|goede\|aanbevolen\|populairste)\b.*\b(software\|programma\|app\|apps\|tool\|tools\|systeem\|pakket\|oplossing)\b` |
| 6 | Alternative / switching | `(?i)\b(alternatief\|alternatieven\|concurrent\|concurrenten\|vergelijkbaar met\|in plaats van\|overstappen\|vervangen\|vervanger)\b` |
| 7 | Comparison | `(?i)\b(vs\.?\|versus\|vergelijk\|vergelijken\|vergelijking\|verschil tussen)\b` |
| 8 | Price (add an exclude filter for 'free') | `(?i)\b(prijs\|prijzen\|kosten\|kost\|tarief\|tarieven\|abonnement\|licentie\|per (gebruiker\|maand\|monteur))\b` |
| 9 | Ready to buy | `(?i)\b(kopen\|aanschaffen\|demo\|proefaccount\|proefperiode\|uitproberen\|aanmelden\|afspraak)\b` |
| 10 | Reviews and experiences | `(?i)\b(review\|reviews\|ervaring\|ervaringen\|beoordeling\|beoordelingen\|betrouwbaar\|nadelen\|voor- en nadelen\|g2\|capterra\|trustpilot\|reddit)\b` |
| 11 | Company size | `(?i)\b(zzp\|zzp'er\|zzpers\|eenmanszaak\|klein bedrijf\|kleine bedrijven\|mkb\|grote bedrijven\|team)\b` |
| 12 | Industry or role | `(?i)\b(installateur\|installateurs\|installatiebedrijf\|elektricien\|loodgieter\|hvac\|koeltechniek\|schoonmaak\|bouw\|aannemer\|hovenier\|onderhoudsbedrijf\|servicebedrijf\|monteur\|monteurs\|planner)\b` |
| 13 | How-to + problem | `(?i)\b(hoe\|manier om\|manieren om)\b.*\b(automatiseren\|bijhouden\|registreren\|plannen\|verminderen\|besparen\|beheren\|factureren\|digitaliseren)\b` |
| 14 | Pain / wants to switch | `(?i)\b(te duur\|werkt niet\|probleem met\|problemen met\|storing\|opzeggen\|beperkingen\|traag)\b` |
| 15 | Integrations | `(?i)\b(koppeling\|koppelingen\|koppelen\|integratie\|integraties\|api\|exact\|afas\|snelstart\|moneybird\|twinfield\|2ba\|e-boekhouden)\b` |
| 16 | Security and privacy | `(?i)\b(avg\|gdpr\|iso ?27001\|sso\|privacy\|beveiliging\|datalek\|verwerkersovereenkomst)\b` |
| 17 | Rollout and bigger teams | `(?i)\b(enterprise\|meerdere gebruikers\|licenties\|implementatie\|onboarding\|invoeren\|migratie\|overstap)\b` |
| 18 | Looking for current info | `(?i)\b(nieuw\|nieuwe\|nieuwste\|actueel\|dit jaar\|2026\|2027)\b` |
| 19 | Templates and tools | `(?i)\b(template\|sjabloon\|voorbeeld\|checklist\|format\|excel\|download\|calculator\|rekentool)\b` |
| 20 | Brand + question | `(?i)\byourbrand\b.*\b(wat\|hoe\|is\|kan\|kost\|prijs\|ervaring\|ervaringen\|review\|vs\|alternatief)\b` |

### DE

| # | Filter | Regex |
|---|---|---|
| 1 | Long questions (8+ words) | `^(?:\S+\s+){7,}\S+$` |
| 2 | Command form | `(?i)^(zeig\|zeige\|gib\|hilf\|finde\|empfiehl\|nenne\|vergleiche\|liste)\b` |
| 3 | Starts with a question word | `(?i)^(wer\|was\|warum\|wieso\|welche\|welcher\|welches\|wie\|kann\|gibt es\|ist\|sind\|soll\|sollte\|wann\|wo)\b` |
| 4 | Need + context | `(?i)\b(ich suche\|wir suchen\|suche nach\|brauche\|benötige\|für mein\|für unser\|für unsere)\b` |
| 5 | Asks for a tool recommendation | `(?i)\b(beste\|besten\|top\|gute\|empfohlene)\b.*\b(software\|programm\|app\|apps\|tool\|tools\|system\|anbieter)\b` |
| 6 | Alternative / switching | `(?i)\b(alternative\|alternativen\|konkurrent\|konkurrenten\|statt\|stattdessen\|wechseln\|umsteigen\|ersetzen)\b\|ähnlich wie` |
| 7 | Comparison | `(?i)\b(vs\.?\|versus\|vergleich\|vergleichen\|unterschied zwischen)\b` |
| 8 | Price (add an exclude filter for 'free') | `(?i)\b(preis\|preise\|kosten\|kostet\|tarif\|tarife\|abo\|abonnement\|lizenz\|pro (nutzer\|monat\|monteur))\b` |
| 9 | Ready to buy | `(?i)\b(kaufen\|demo\|testversion\|testen\|anmelden\|termin)\b` |
| 10 | Reviews and experiences | `(?i)\b(erfahrung\|erfahrungen\|bewertung\|bewertungen\|nachteile\|vor- und nachteile\|g2\|capterra\|trustpilot\|reddit)\b` |
| 11 | Company size | `(?i)\b(kleinunternehmen\|kleine unternehmen\|kleinbetrieb\|einzelunternehmer\|mittelstand\|kmu\|handwerksbetrieb\|team)\b` |
| 12 | Industry or role | `(?i)\b(handwerker\|handwerk\|elektriker\|installateur\|sanitär\|shk\|heizung\|klima\|reinigung\|gebäudereinigung\|bau\|gartenbau\|monteur\|monteure\|techniker\|disponent)\b` |
| 13 | How-to + problem | `(?i)\b(wie\|wie kann ich)\b.*\b(automatisieren\|erfassen\|planen\|reduzieren\|sparen\|verwalten\|abrechnen\|digitalisieren)\b` |
| 14 | Pain / wants to switch | `(?i)\b(zu teuer\|funktioniert nicht\|probleme mit\|problem mit\|kündigen\|langsam)\b` |
| 15 | Integrations | `(?i)\b(schnittstelle\|schnittstellen\|integration\|anbindung\|verbinden\|api\|datev\|lexware\|sevdesk\|lexoffice\|sage)\b` |
| 16 | Security and privacy | `(?i)\b(dsgvo\|gdpr\|iso ?27001\|sso\|datenschutz\|sicherheit\|serverstandort)\b` |
| 17 | Rollout and bigger teams | `(?i)\b(enterprise\|mehrere benutzer\|lizenzen\|einführung\|implementierung\|onboarding\|umstellung\|migration)\b` |
| 18 | Looking for current info | `(?i)\b(neu\|neue\|neueste\|aktuell\|dieses jahr\|2026\|2027)\b` |
| 19 | Templates and tools | `(?i)\b(vorlage\|vorlagen\|muster\|beispiel\|checkliste\|excel\|download\|rechner)\b` |
| 20 | Brand + question | `(?i)\byourbrand\b.*\b(was\|wie\|ist\|kann\|kosten\|preis\|erfahrung\|erfahrungen\|bewertung\|vs\|alternative)\b` |

### PT (pt-PT)

| # | Filter | Regex |
|---|---|---|
| 1 | Long questions (8+ words) | `^(?:\S+\s+){7,}\S+$` |
| 2 | Command form | `(?i)^(mostra\|mostre\|indica\|recomenda\|sugere\|lista\|compara\|explica\|ajuda\|encontra\|quais os melhores\|quais são os melhores)\b` |
| 3 | Starts with a question word | `(?i)^(quem\|o que\|porque\|qual\|quais\|como\|pode\|posso\|devo\|quando\|onde\|existe)\b` |
| 4 | Need + context | `(?i)\b(preciso\|precisamos\|procuro\|procuramos\|para a minha\|para a nossa\|para o meu\|para o nosso)\b` |
| 5 | Asks for a tool recommendation | `(?i)\b(melhor\|melhores\|top\|recomendado\|recomendados)\b.*\b(software\|programa\|aplicação\|app\|apps\|ferramenta\|ferramentas\|sistema\|plataforma)\b` |
| 6 | Alternative / switching | `(?i)\b(alternativa\|alternativas\|concorrente\|concorrentes\|semelhante a\|em vez de\|mudar de\|substituir)\b` |
| 7 | Comparison | `(?i)\b(vs\.?\|versus\|comparar\|comparação\|diferença entre)\b` |
| 8 | Price (add an exclude filter for 'free') | `(?i)\b(preço\|preços\|custo\|custos\|quanto custa\|tarifário\|subscrição\|licença\|por (utilizador\|mês\|técnico))\b` |
| 9 | Ready to buy | `(?i)\b(comprar\|demo\|demonstração\|experimentar\|teste\|registar\|marcar reunião)\b` |
| 10 | Reviews and experiences | `(?i)\b(opinião\|opiniões\|avaliação\|avaliações\|vale a pena\|vantagens e desvantagens\|desvantagens\|g2\|capterra\|reddit)\b` |
| 11 | Company size | `(?i)\b(pequenas empresas\|pequena empresa\|pme\|pmes\|trabalhador independente\|empresário em nome individual\|equipa)\b` |
| 12 | Industry or role | `(?i)\b(instalador\|instaladores\|eletricista\|canalizador\|avac\|climatização\|frio\|limpeza\|construção\|jardinagem\|manutenção\|técnico\|técnicos)\b` |
| 13 | How-to + problem | `(?i)\b(como\|formas de)\b.*\b(automatizar\|registar\|planear\|reduzir\|poupar\|gerir\|faturar\|digitalizar)\b` |
| 14 | Pain / wants to switch | `(?i)\b(demasiado caro\|não funciona\|problemas com\|problema com\|cancelar\|limitações\|lento)\b` |
| 15 | Integrations | `(?i)\b(integração\|integrações\|ligação\|ligar\|api\|moloni\|jasmin\|primavera\|phc\|invoicexpress\|toconline)\b` |
| 16 | Security and privacy | `(?i)\b(rgpd\|gdpr\|iso ?27001\|sso\|privacidade\|segurança\|proteção de dados)\b` |
| 17 | Rollout and bigger teams | `(?i)\b(vários utilizadores\|licenças\|implementação\|onboarding\|migração\|mudança)\b` |
| 18 | Looking for current info | `(?i)\b(novo\|nova\|novidades\|atual\|este ano\|2026\|2027)\b` |
| 19 | Templates and tools | `(?i)\b(modelo\|modelos\|template\|exemplo\|checklist\|lista de verificação\|excel\|download\|calculadora)\b` |
| 20 | Brand + question | `(?i)\byourbrand\b.*\b(o que\|como\|pode\|preço\|custa\|opinião\|vs\|alternativa)\b` |

### Competitor filter
`(?i)\b(competitor1|competitor2|competitor3)\b`. Use it to see where you
already show up for competitor queries. Combine it with filter 6 or 7 to
get the queries with the clearest buying intent.

## Result (general, 90 days, NL/DE/PT)
- **Long questions (filter 1) are the biggest group by far, and they get
  zero clicks** even though they mostly rank in positions 1–5. They are
  conversational queries, probably from AI Mode. Optimising CTR is
  pointless here; the page has to contain the answer literally, so that it
  gets cited.
- Long questions on one theme are often **spread over 3–4 pages**. Choose
  one page to answer the question and let the others link to it.
- **"Best X" queries in positions 5–20 were the clearest content
  opportunities.** The biggest one was a "best quote software" query with
  no list page for it at all, plus "best software for [industry]" in German.
- **Brand + "alternative"** showed many of our pages in poor positions for
  "[brand] alternative". People are looking for alternatives to *us*. That
  is a churn signal for sales/CS, not a content opportunity.
- One page ranked poorly for the exact phrase "replace paper work orders",
  because that wording wasn't on the page.

## What we changed
A prioritised list of five actions:
- a "best quote software" list;
- a definition block and comparison table on a German industry page;
- FAQs that answer the long questions literally;
- a "replace paper work orders" heading;
- one canonical answer page for a question that was spread over four pages.

## Re-run
Monthly, per language, with filters 1, 5 and 6. Measure each action 4
weeks after it goes live.
