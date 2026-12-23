# Getting started with the AEO and GEO Toolkit for B2B Websites

By Optise and Helix GTM Consulting.

**Try:** "Audit https://yourcompany.com/pricing for AI search. Why isn't ChatGPT citing it?"

The toolkit is designed for English-language websites: the page you audit and the buyer prompts should be in English.

## Access

The full v1.3 experience (10-rule operating framework, Verification Log appendix, mandatory disclaimer, claim tagging) requires the plugin marketplace architecture in **Claude Code** or **Cowork**.

```
# Claude Code
/plugin marketplace add shashwatgtm/optise-helix-aeo-skills
/plugin install optise-helix-aeo-toolkit@optise-helix-aeo-skills

# Cowork
claude plugin marketplace add shashwatgtm/optise-helix-aeo-skills
claude plugin install optise-helix-aeo-toolkit@optise-helix-aeo-skills
```

claude.ai uploads run the core skill logic but don't load the shared v1.3 references (see README for the current limitation). The quick tests below assume you're in Claude Code or Cowork.

---

## First 5 minutes

### Test 1: Build your prompt pack

Start here. Every other skill builds on this output.

"Build a prompt pack for [your company]. We sell [product category] to [buyer persona] in [EU market, e.g. DACH, France, Nordics]. Our top 3 competitors are [Competitor A], [Competitor B], [Competitor C]."

What you should see:
- 25 AEO prompts ranked by "decides deals" on a scale of 1 to 5
- Coverage across 6 Optise categories (Shortlist, Pricing, Implementation, EU Privacy, Integration, Role-based)
- A top-10 list ordered by build priority, with each prompt mapped to a target page
- A handoff suggestion to the next skill (for example `eu-trust-centre` if several prompts are EU Privacy prompts and you have no Trust Centre page)
- A Verification Log appendix at the end
- The mandatory disclaimer as the final block

### Test 2: Audit a specific page

"Run a FITq audit on [URL, e.g. https://www.yourcompany.com/pricing] for the prompt 'best [your category] for European mid-market'."

What you should see:
- A 4-signal score: Findability, Intent match, Trust, Quoteability
- An overall FITq score with grade band (A/B/C/D/F)
- Specific issues with line-item severity (e.g. "no BLUF in first 100 words", "no JSON-LD schema", "EU data residency not stated")
- A Verification Log showing which page facts were extracted vs. inferred
- A handoff suggestion to `bluf-writer` if quoteability is low

### Test 3: Generate a Trust Centre page

"Generate a Trust Centre page for [your company]. We're a [SaaS / fintech / HR tech / etc.] platform serving EU customers. Our data is hosted in [region]. We are [SOC 2 / ISO 27001 / GDPR-compliant]. We use [list any AI features that touch personal data]."

What you should see:
- Answers to all 8 canonical EU buyer compliance questions
- JSON-LD schema for each answer (with currency-checked schema types, no deprecated FAQPage if irrelevant)
- Explicit `[User to add: ...]` placeholders for facts you didn't supply
- AI Act classification correctly applied if AI features are described (Annex III high-risk vs. limited-risk)
- A Verification Log appendix tagging each claim as `[VERIFIED]`, `[INFERRED]`, or `[USER-CONFIRMED · awaiting input]`

## Other skills in the toolkit

- **race-audit**: Use when you need an AI agent evaluation score (different from FITq, focused on Requirements/Actions/Constraints/Evidence for autonomous buying agents)
- **bluf-writer**: Use after fitq-audit flags low quoteability. It generates the actual replacement text using 6 Optise BLUF patterns.
- **aeo-tracker**: Use after prompt-pack-builder. It sets up weekly tracking on the 3 KPIs (Citation Rate, Prominence, Competitor Delta).

## Tips for best results

**Name your competitors explicitly.** "Top 3 competitors" produces sharper prompts than "we have several competitors," because the pack includes competitor-named prompts (for example "[Competitor] alternatives"). The skill never invents competitor names you did not give it.

**Specify the EU market.** "DACH" produces different prompt patterns than "France" or "Nordics" because regulatory acronyms (BSI C5, DiGA, DORA, ANSSI SecNumCloud) and buyer language differ.

**Provide actual URLs for audits.** `fitq-audit` and `race-audit` need a real, live, public URL. The skill web-fetches the page. Paywalled or login-gated URLs return useful errors but no audit.

**Read the Verification Log.** Every skill output ends with one. Claims tagged `[USER-CONFIRMED · awaiting input]` are the highest-priority items to address before publishing.

**Always cross-check before publication.** These skills are directionally correct around 75% of the time. Cross-check cited sources for currency (M&A activity, regulatory dates, schema deprecations), competitor claims against company announcements, and legal citations against primary sources.

**Start a fresh session.** Each skill runs best in a clean session. The Rule 0 preflight will prompt you to `/clear` if the session context is already loaded with unrelated work.
