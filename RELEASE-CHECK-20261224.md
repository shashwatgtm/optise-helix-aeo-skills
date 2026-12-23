# Release check for the Optise and Helix AEO skills

**Recommendation.** Resolve the inconsistent scoring rules, unsupported performance statements and conflicting network assurances before relying on a new release. Three interactive tests still need a supported Claude session.

Repository `shashwatgtm/optise-helix-aeo-skills`

Default branch `master` at `d4d4716fff0aa0b30e53377d522449917a378284`

Review branch `codex/release-check-optise-helix-aeo-skills-20261224`

Report `RELEASE-CHECK-20261224.md`

| Check | Result at the base commit |
| --- | --- |
| 1. Inventory | 42 files, 70,511 words, six skills, 29 references, two manifests. |
| 2. Frontmatter | Six valid headers. Five descriptions lack a scope exclusion. |
| 3. Triggers | 45 description entries, 49 explicit entries and 26 conditions. Seven of 15 pairs merit review. |
| 4. Tests | Three blocked. Zero automated suites or executable scripts. Three of 14 sample JSON blocks fail to parse. |
| 5. Links | No missing intended package target. 13 paths need context. 28 distinct external URLs. |
| 6. Text | 725 dash hits. No visible exclamation, prohibited Product Hunt statement or confirmed private name. |
| 7. Claims | 47 groups for source review. |
| 8. Versions | One version declared across two manifests. Six skill versions disagree with README. |
| 9. Scope | One report. No fixes applied. |

## 1. Inventory

Each file ID below identifies one path at the base commit. For example, F22 L171 means line 171 of the FITq SKILL.md. Counts use whitespace separated words including markup and YAML. Dates use the most recent Git committer date for each path. Folder totals include local references once per copy.

The plugin root is `plugins/optise-helix-aeo-toolkit/`. Each skill folder sits under its `skills/` directory.

| Skill folder or scope | Files | Words | Latest commit |
| --- | --- | --- | --- |
| `optise-helix-aeo-tracker` | F09, F10, F11, F12, F13 | 7711 | 2026-11-26 |
| `optise-helix-bluf-writer` | F14, F15, F16, F17 | 6799 | 2026-11-12 |
| `optise-helix-eu-trust-centre` | F18, F19, F20, F21 | 8451 | 2026-11-12 |
| `optise-helix-fitq-audit` | F22, F23, F24, F25, F26, F27, F28 | 16188 | 2026-11-12 |
| `optise-helix-prompt-pack-builder` | F29, F30, F31, F32, F33, F34 | 9734 | 2026-11-12 |
| `optise-helix-race-audit` | F35, F36, F37, F38, F39, F40, F41 | 14041 | 2026-11-12 |
| Shared references | F07, F08 | 4100 | 2026-10-02 |
| Manifests | F00, F06 | 296 | 2026-11-12 |
| Other root files | F01 to F05 | 3191 | 2026-11-19 |
| All tracked files | 42 | 70511 | 2026-11-26 |

The six folders contain six SKILL.md files and 27 local references. Two references are shared at plugin level. No scripts, assets, test harnesses, additional manifests or `.codex-plugin` directory are tracked.

| ID | Repository path | Words | Date |
| --- | --- | --- | --- |
| F00 | `.claude-plugin/marketplace.json` | 154 | 2026-11-12 |
| F01 | `.gitignore` | 40 | 2026-11-09 |
| F02 | `GETTING-STARTED.md` | 742 | 2026-11-12 |
| F03 | `LICENSE` | 464 | 2026-09-25 |
| F04 | `README.md` | 1727 | 2026-11-19 |
| F05 | `SECURITY.md` | 218 | 2026-11-12 |
| F06 | `plugins/optise-helix-aeo-toolkit/.claude-plugin/plugin.json` | 142 | 2026-11-12 |
| F07 | `plugins/optise-helix-aeo-toolkit/references/operating-principles.md` | 3399 | 2026-10-02 |
| F08 | `plugins/optise-helix-aeo-toolkit/references/plugin-specific-rules.md` | 701 | 2026-09-24 |
| F09 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-aeo-tracker/SKILL.md` | 4322 | 2026-11-26 |
| F10 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-aeo-tracker/references/anti-hallucination-base.md` | 684 | 2026-11-09 |
| F11 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-aeo-tracker/references/personas.md` | 759 | 2026-04-13 |
| F12 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-aeo-tracker/references/prompt-categories.md` | 1008 | 2026-04-13 |
| F13 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-aeo-tracker/references/tracker-rubric.md` | 938 | 2026-04-13 |
| F14 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-bluf-writer/SKILL.md` | 4059 | 2026-11-12 |
| F15 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-bluf-writer/references/anti-hallucination-base.md` | 684 | 2026-11-09 |
| F16 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-bluf-writer/references/bluf-patterns.md` | 1297 | 2026-10-03 |
| F17 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-bluf-writer/references/personas.md` | 759 | 2026-04-13 |
| F18 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-eu-trust-centre/SKILL.md` | 5085 | 2026-11-12 |
| F19 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-eu-trust-centre/references/anti-hallucination-base.md` | 684 | 2026-11-09 |
| F20 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-eu-trust-centre/references/eu-buyer-questions.md` | 1923 | 2026-09-24 |
| F21 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-eu-trust-centre/references/personas.md` | 759 | 2026-04-13 |
| F22 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/SKILL.md` | 5124 | 2026-11-12 |
| F23 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/references/anti-hallucination-base.md` | 684 | 2026-11-09 |
| F24 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/references/common-fixes.md` | 2164 | 2026-11-09 |
| F25 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/references/eu-buyer-language.md` | 1511 | 2026-09-24 |
| F26 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/references/fitq-rubric.md` | 1370 | 2026-04-13 |
| F27 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/references/page-fetch-method.md` | 4576 | 2026-11-09 |
| F28 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-fitq-audit/references/personas.md` | 759 | 2026-04-13 |
| F29 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-prompt-pack-builder/SKILL.md` | 4860 | 2026-11-12 |
| F30 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-prompt-pack-builder/references/anti-hallucination-base.md` | 684 | 2026-11-09 |
| F31 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-prompt-pack-builder/references/eu-buyer-language.md` | 1511 | 2026-09-24 |
| F32 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-prompt-pack-builder/references/personas.md` | 759 | 2026-04-13 |
| F33 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-prompt-pack-builder/references/prompt-categories.md` | 1008 | 2026-04-13 |
| F34 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-prompt-pack-builder/references/scoring-rubric.md` | 912 | 2026-09-24 |
| F35 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/SKILL.md` | 3875 | 2026-11-12 |
| F36 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/references/anti-hallucination-base.md` | 684 | 2026-11-09 |
| F37 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/references/eu-buyer-language.md` | 1511 | 2026-09-24 |
| F38 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/references/not-ideal-for-templates.md` | 1434 | 2026-04-13 |
| F39 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/references/page-fetch-method.md` | 4576 | 2026-11-09 |
| F40 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/references/personas.md` | 759 | 2026-04-13 |
| F41 | `plugins/optise-helix-aeo-toolkit/skills/optise-helix-race-audit/references/race-rubric.md` | 1202 | 2026-04-13 |

## 2. Frontmatter

All six YAML headers parse. All names match their folders, use lowercase letters and single hyphens, avoid reserved names and fit 64 characters. All descriptions state a use case, contain no angle brackets and fit 1,024 characters, counting the final YAML newline. No stricter local limit surfaced. The owner requested a scope exclusion in each description. A safeguard against making up facts or a promise about writing style does not tell the loader which requests to decline.

| File | Name L2 length | Description span and length | Use case | Scope exclusion |
| --- | --- | --- | --- | --- |
| F09 | 24 | L3 to L14, 761 | Pass | Missing. Exclude page audits and new prompt packs per L470 to L473. |
| F14 | 24 | L3 to L13, 734 | Pass | Missing. Exclude full pages, product copy and social posts per L409 to L412. |
| F18 | 28 | L3 to L15, 842 | Pass | Missing. Exclude policies and set the audit boundary per L554 to L558. |
| F22 | 23 | L3 to L14, 806 | Pass | Missing. Exclude copywriting, prompt research and ordinary SEO per L475 to L479. |
| F29 | 32 | L3 to L15, 841 | Pass | Missing. Exclude page writing and general keyword research per L425 to L429. |
| F35 | 23 | L3 to L14, 768 | Pass | Pass. L11 to L12 sends search citation checks to FITq. |

F18 has 564 lines, above the usual 500 line guidance for a concise skill. The six bodies contain 4,180, 3,909, 4,933, 4,960, 4,705 and 3,724 words in table order. Body size is an advisory observation. Word counts cannot establish token counts.

## 3. Trigger coverage

Across six descriptions there are 45 trigger entries including the FITq alias and URL condition. Section 8 adds 49 explicit entries and 26 contextual conditions. Counts include repeated entries between fields. The rows preserve trigger wording and group conditions separately.

### F09 optise-helix-aeo-tracker

| Source | Triggers |
| --- | --- |
| Description L3 to L14 | `track our AI search visibility` • `how often does ChatGPT mention us` • `set up AI citation tracking` • `is our AEO work paying off` • `compare our AI citations with competitors` • `which prompts cite us` • `analyse our tracker data` |
| Explicit L454 to L461 | `set up AEO tracking` • `track AI search citations` • `AEO measurement` • `weekly tracker` • `track which prompts are working` • `citation rate tracking` • `Optise tracker` • `Optise AEO tracker` |
| Context L464 to L467 | User has just run `optise-helix-prompt-pack-builder` and asks "what next" • User mentions tracking, measurement, weekly review AND AI engines • User has 4+ weeks of citation data and asks for analysis • User asks "how do I know if AEO is working" |

### F14 optise-helix-bluf-writer

| Source | Triggers |
| --- | --- |
| Description L3 to L13 | `write an answer block for this page` • `rewrite my intro so ChatGPT quotes it` • `make this page citable by AI` • `write a page opener for AI search` • `give me a short answer AI engines can lift` • `fix the intro the audit flagged` • `write a BLUF` |
| Explicit L394 to L400 | `write a BLUF` • `write me an answer block` • `write a page opener for AEO` • `rewrite my intro for AI search` • `write a BLUF for [prompt]` • `Optise BLUF writer` • `citation-ready intro` |
| Context L403 to L406 | User mentions a specific buyer prompt AND asks for "copy" or "text" • User has just run `optise-helix-fitq-audit` and the top fix was "add BLUF" • User mentions "answer block" or "40-60 words" • User asks for help writing a page opener |

### F18 optise-helix-eu-trust-centre

| Source | Triggers |
| --- | --- |
| Description L3 to L15 | `write our Trust Centre page` • `GDPR FAQ page` • `list our subprocessors` • `write a DPA request page` • `audit our trust page` • `make our security page answer EU buyer questions` • `what do European buyers need to see before they buy` |
| Explicit L536 to L544 | `generate a Trust Centre page` • `write my EU Trust Centre` • `answer the 8 EU buyer questions` • `GDPR FAQ page` • `DPA page` • `subprocessor disclosure page` • `compliance FAQ` • `Optise Trust Centre` • `EU compliance page` |
| Context L547 to L551 | User mentions GDPR, DPA, subprocessors, or data residency AND asks for page content • User has just run FITq audit that flagged Trust < 15 on an EU market page • User has just run prompt-pack-builder with 4+ Cat 4 (EU Privacy) prompts • User mentions selling into EU AND asks about compliance pages • User in a regulated vertical asking about compliance |

### F22 optise-helix-fitq-audit

| Source | Triggers |
| --- | --- |
| Description L3 to L14 | `why isn't ChatGPT citing my page` • `audit my page for AI search` • `AEO audit` • `GEO audit` • `LLM SEO audit` • `is my site visible in AI search` • `is my page ready for AI Overviews` • `check my page for AI citation readiness` • `URL with an AI search question` • `FITq audit` |
| Explicit L458 to L466 | `audit this URL for FITq` • `FITq audit` • `AI search citation readiness check` • `is my page being cited by ChatGPT` • `why isn't my page being cited` • `AEO audit for [URL]` • `AI visibility check` • `Optise audit` • `score my page for AI search` |
| Context L469 to L472 | When user pastes a URL AND asks any AEO/AI-search question • When user mentions a specific page AND asks "what's wrong with it" • When user has just run `optise-helix-prompt-pack-builder` AND mentions a target page • When user mentions ChatGPT, Perplexity, Gemini, or AI Overviews AND mentions "my page" / "my site" |

### F29 optise-helix-prompt-pack-builder

| Source | Triggers |
| --- | --- |
| Description L3 to L15 | `what do buyers ask ChatGPT about our category` • `what should we rank for in ChatGPT` • `what prompts should we track for AI search` • `what questions should our pages answer for AI` • `what do buyers ask AI about us` • `prompt research for AI search` • `build an AEO prompt pack` |
| Explicit L407 to L415 | `build me an AEO prompt pack` • `what AI search prompts should I rank for` • `what do European B2B buyers ask ChatGPT about [my category]` • `AI search prompt research` • `prompt pack for [my product / category]` • `what should we rank for in ChatGPT / Perplexity / Gemini` • `Optise prompt pack` • `Helix prompt pack` • `generate AEO prompts` |
| Context L418 to L422 | When user mentions "AEO" AND "prompts" in the same message • When user mentions a B2B category AND a European market in the same message • When user mentions a competitor name AND asks "what do buyers search for" • When memory contains a prior AEO conversation AND user asks "what's next" • When user has just read the Optise EU AEO Playbook (memory or conversation evidence) and asks "where do I start" |

### F35 optise-helix-race-audit

| Source | Triggers |
| --- | --- |
| Description L3 to L14 | `will AI agents recommend our product` • `can an AI agent shortlist us` • `audit my page for AI agents` • `is my pricing page clear enough for AI agents` • `agent readiness audit` • `add a not ideal for section` • `RACE audit` |
| Explicit L421 to L427 | `RACE audit` • `agent readiness audit` • `AI agent evaluation check` • `will AI agents recommend my page` • `audit for agent readability` • `Optise RACE framework` • `not ideal for section audit` |
| Context L430 to L433 | User mentions AI agents AND a specific URL • User mentions "procurement" or "buyer evaluation" AND a URL • User has just run FITq and asks "what else" • User mentions "not ideal for" or "constraints" |

### Routing risks

I compared all 15 local pairs. Seven could select the wrong skill on one ordinary request. These are static judgments. There was no live loader run.

| Pair | Request that could load either skill | How to distinguish them |
| --- | --- | --- |
| F18 L11 to L12, L118, L558 and F22 L469 to L472 | Audit our Trust Centre at this URL | F18 advertises audits but delegates them and later excludes them. Use F18 for the eight question review and F22 for page scoring. |
| F22 L469 to L472 and F35 L430 to L436 | Will an AI agent find and recommend this page in search | Use F35 for procurement or shortlisting and F22 for search citations. Both accept a URL. |
| F09 L9 to L12 and F22 L461 to L464 | Is ChatGPT citing my page | Ask whether the goal is measured mentions over time or an explanation of page readiness. |
| F09 L458, L464 to L467 and F29 L11 to L13, L418 to L421 | Which AEO prompts should I track next | F29 selects new prompts. F09 measures a supplied list. Both claim the next step. |
| F14 L8 to L11, L403 and F22 L469 to L472 | Make this page citable by AI | Request for an opener selects F14. Diagnosis selects F22. A URL alone cannot decide. |
| F14 L403 to L406 and F18 L547, L557 | Write a short GDPR answer block for our page | Single answer selects F14. A complete compliance section or page selects F18. |
| F18 L549 to L551 and F29 L419, L433 | What do EU buyers ask about compliance before buying | Separate research into questions from drafting the compliance page. |

The remaining pairs showed distinct deliverables or an explicit handoff. F08 L35 mentions three plugins without naming the others. The documentation names no other Helix skill repository. No outside repository was opened.

## 4. Tests and scripts

F02 L23 requires Claude Code or Cowork for the three quick tests. Neither launcher was found. No external example URL was requested. The instructions at F07 L215 to L221 also require live brand and product checks. The static checks below cannot establish live behavior.

| Repository test | Result | Evidence and blocker |
| --- | --- | --- |
| F02 L29 to L41, prompt pack | Blocked | Needs a supported Claude session and concrete company inputs. F29 L228 to L252 contains 25 sample rows across six categories and L256 to L265 lists ten priorities. The 5 through 1 score counts are 7, 8, 7, 2, 1. |
| F02 L43 to L52, page audit | Blocked | Requires the runtime and a live URL. The sample is a placeholder and fetching it is outside scope. F22 L274 to L281 sums to 78 and grade B, but the component rules disagree. |
| F02 L54 to L63, Trust Centre | Blocked | Requires the runtime and verified compliance inputs. L62 expects classification, but F18 L523 requires the user to supply the risk class. The prompt at L56 does not supply it. |
| Test suites and script examples | None | All 42 tracked files inspected. F27 and F39 L5, L280 to L315 and L323 to L327 describe a retired script and historical checks. F07 L14 describes an old validation matrix. No runnable fixtures or commands accompany these accounts. |

### Additional offline checks

| Check | Result | Evidence |
| --- | --- | --- |
| Strict JSON parsing of 14 skill examples | 11 pass, 3 fail | F18 L370 and L450 contain line comments. F29 L316 contains an unquoted ellipsis. Treat these as abbreviated examples until valid. F18 L455 also leaves the question list empty despite L171 requiring eight. |
| Successful JSON blocks by opening fence | Pass | F09 L352, L365. F14 L283, L295. F18 L398, L428. F22 L361, L370. F29 L290. F35 L330, L335. |
| BLUF lengths | 6 pass | F14 L233, L236, L239 and L303, L308, L314 each form a set of 40, 50 and 60 words by whitespace. |
| FITq consistency | Fail | F22 L157 to L158 award four points each for tables and lists. L192 awards eight for either. L155 assigns organization markup to Quoteability while L188 assigns it to Trust. L278 deducts two points for size while L147 gives two of five and L171 omits size. |
| RACE worked total | Pass with a scoring concern | F35 L247 to L254 adds to 62 and grade C. L251 describes neither list nor markup. Without those two five point items, L146 to L150 allow at most 15, below the example score of 18. |
| Tracker calendar and grades | Fail | F09 L228, L245 and L254 use 12 April 2026, a Sunday, for a Monday series. L289 to L291 and F13 L33 to L35 overlap at 10% and 20%. F09 L271 counts mentions even when the separate linked citation flag at L233 is false. |
| Disclosure of network behavior | Fail | F05 L7 promises checks before every connection. F27 and F39 L325 say the web route relies on its own tool. F04 L166 promises contact only with a supplied address and a 5 MB limit. F07 L215 to L221 requires additional lookups, F27 and F39 L42 describe a separate robots check and L237 cannot confirm size for web fetches. This is a documentation discrepancy. No live safety test ran. |

## 5. Links and references

Both manifests parse. The marketplace source directory exists. The README tree at F04 L78 to L90 matches disk. All named skill handoffs resolve. All 12 mandatory shared file paths in the six Section 0 blocks resolve.

| Check | Count | Finding |
| --- | --- | --- |
| Relative Markdown hyperlinks | 0 | The six inline source links in F10, F15, F19, F23, F30 and F36 L56 are external. |
| File mentions | 141 | Includes bare SKILL.md, other Markdown names, marketplace.json and LICENSE. Two CLAUDE.md examples at F08 L45 to L46 describe personal and project configuration outside the package. All 139 remaining mentions have a target in the intended scope. |
| Paths with slashes inside those 139 mentions | 79 | 66 resolve from the containing folder. The 13 below depend on another base. None of the intended files is absent. |
| HTML sample links | 4 | F22 L295 and F24 L176, L184, L209 contain website paths for authors and research. They are templates for another site and have no local target. Output slugs and the weekly CSV filename are examples. |
| External HTTP and HTTPS addresses | 28 distinct, 72 uses | Includes mock, schema and error examples. No content URL was fetched. |

| Source | Literal path | Resolution |
| --- | --- | --- |
| F04 L147 | `references/operating-principles.md` | F07 under the plugin root. Use the full repository path already shown at L160. |
| F04 L166 and F05 L7 | `references/page-fetch-method.md` | Both explicitly mean F27 and F39 under the audit folders. |
| F07 L324 twice | `references/operating-principles.md` and `references/plugin-specific-rules.md` | Plugin relative paths to F07 and F08, which are siblings here. |
| F10, F15, F19, F23, F30, F36 at L14 | `references/page-fetch-method.md` | All six copies explicitly point to the two audits, F27 and F39. Four skill folders lack a local copy by design. |
| F24 L218 | `references/page-fetch-method.md` | F27 is in the same directory. The text assumes the skill root. |
| F35 L129 | `optise-helix-fitq-audit/SKILL.md` | F22 is in a sibling folder. Use `../optise-helix-fitq-audit/SKILL.md` from F35. |

### External address register

Locations use file ID plus line. Repeated entries on one line count separately. Addresses are literal text for offline review.

| URL | Locations |
| --- | --- |
| `https://gtmhelix.com` | F00 L6, F04 L3, F06 L43 |
| `https://yourcompany.com/pricing` | F00 L35, F02 L5, F04 L7, F06 L5, F14 L24, F22 L25, F35 L25 |
| `https://www.yourcompany.com/pricing` | F02 L45 |
| `https://gtmhelix.com/fractional-cmo/` | F04 L11, F04 L13, F04 L23, F14 L26, F22 L27 |
| `https://tools.gtmhelix.com/plugins/optise-helix-aeo-toolkit/` | F04 L32, F06 L9 |
| `https://github.com/shashwatgtm/optise-helix-aeo-skills#readme` | F06 L10 |
| `https://tools.gtmhelix.com/#questions` | F06 L11 |
| `https://tools.gtmhelix.com/privacy/` | F06 L12 |
| `https://github.com/shashwatgtm/optise-helix-aeo-skills/blob/master/LICENSE` | F06 L13 |
| `https://github.com/shashwatgtm/optise-helix-aeo-skills` | F06 L14, F27 L36, F39 L36 |
| `https://optise.com` | F06 L39 |
| `https://www.pipedrive.com/` | F09 L214, F29 L219 |
| `https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2` | F10 L56, F15 L56, F19 L56, F23 L56, F30 L56, F36 L56 |
| `https://trustcenter.pipedrive.com/` | F14 L280, F14 L287, F18 L265, F18 L305, F18 L425 |
| `https://www.pipedrive.com/en/subprocessors` | F14 L280, F14 L288, F18 L425, F18 L437 |
| `https://schema.org` | F18 L351, F18 L400, F18 L453, F24 L231 |
| `https://www.example.com/features/site-audit/` | F22 L271 |
| `https://www.example.net` | F22 L321, F22 L326, F22 L342, F27 L223, F39 L223 |
| `https://www.example.com/service-desk/` | F22 L363, F22 L372 |
| `http://schema.org/Name` | F27 L140, F39 L140 |
| `https://schema.org/Name` | F27 L140, F39 L140 |
| `https://tools.gtmhelix.com` | F27 L284, F39 L284 |
| `https://tools.gtmhelix.com/` | F27 L294, F39 L294 |
| `https://www.anthropic.com` | F27 L301, F27 L308, F39 L301, F39 L308 |
| `https://www.example.com/compare/brand-vs-tool-y` | F35 L244 |
| `https://www.example.net/compare` | F35 L297 |
| `https://www.example.net/` | F35 L311 |
| `https://www.example.com/implementation` | F35 L331, F35 L337 |

| Bare host, path or variable | Locations |
| --- | --- |
| `claude.ai` | F02 L23, F04 L65, F04 L67, F04 L69, F04 L69, F04 L71 |
| `{brand}.com/sitemap` | F07 L54 |
| `trust.{brand}.com` | F07 L55 |
| `{brand}.com/trust` | F07 L55 |
| `personio.com/trust/` | F07 L57, F07 L309 |
| `trust.personio.com` | F07 L57 |
| `freshworks.com/legal` | F07 L59 |
| `schema.org` | F07 L106, F07 L108, F09 L40, F14 L44, F18 L41, F22 L50, F22 L188, F26 L94, F26 L113, F29 L39, F35 L38, F35 L148, F41 L37, F41 L53, F41 L63, F41 L106, F41 L117, F24 L166, F26 L123 |
| `cursor.com/pricing` | F07 L193 |
| `{brand}.com` | F07 L228 |
| `you.com` | F13 L106 |
| `pipedrive.com/en/subprocessors` | F14 L303, F18 L446, F14 L308, F14 L314 |
| `trustcenter.pipedrive.com` | F14 L303, F14 L308, F14 L314 |
| `example.com/dpa` | F16 L92 |
| `www.example.com` | F22 L268, F35 L242 |

## 6. Visible text

The scan includes headings, copyable examples, tables, code comments intended for readers and visible documentation trees. It excludes Markdown list markers, separators, arithmetic, comparison operators and hidden Git configuration. En dashes in names and ranges count under the requested rule.

| Rule | Hits | Treatment |
| --- | --- | --- |
| Dash punctuation | 725 on 673 lines in 35 files | 689 em dashes, 34 en dashes, 2 spaced hyphens. Each line appears below. |
| Exclamation marks | 0 | F22 L162 uses a comparison operator. |
| Product Hunt wording | 0 | No Product Hunt occurrence. The approved wording is “ranked below Helix that day”. |
| Client or prospect names | 0 confirmed | No relationship identified in the text or by comparison with available engagement records. A complete private roster was unavailable. Public examples alone do not establish a relationship. |
| Excluded punctuation | 5 | F01 L15 is a configuration comment. F09 L157, L282, L384 and F13 L75 are subtraction. |

Line numbers without a suffix denote one em dash. A multiplier gives the number on that line. Other punctuation is marked by name.

| File | Hits | Lines |
| --- | --- | --- |
| F02 | 11 | 11 (2 em), 33, 45, 60, 67, 68 (2 em), 69 (2 em), 77 |
| F04 | 11 | 87 (1 spaced hyphen), 110, 111, 118, 128, 129, 130, 131, 132, 133, 155 |
| F07 | 54 | 1, 14 (2 em), 24, 28, 46, 51 (2 em), 52, 54, 55, 57, 59, 63, 71, 72, 77, 79, 83, 85, 100 (2 em), 102 (2 em), 106, 111, 112, 113, 126, 132, 138, 141, 143 (3 em), 147, 149, 158, 162, 167 (1 en), 172 (1 en), 173, 181 (2 em + 1 en), 185, 195, 199, 209, 221, 238, 244, 272, 280 |
| F08 | 2 | 1, 56 |
| F09 | 56 | 21 (1 en), 31, 36 (2 em), 40, 42, 46, 49, 50, 62, 68, 91, 95, 96, 97, 98, 99, 100, 108, 109, 110, 111, 115, 119, 120, 121, 122, 176, 210, 251, 262, 264, 265, 288, 289, 290, 291, 292, 298, 304, 306, 312, 316, 327, 328, 333, 334, 339, 347, 394, 425, 429, 433, 445, 447, 451 |
| F10 | 10 | 1 (1 en), 3 (1 em + 1 en), 18, 24, 71, 72, 73, 74, 75 |
| F11 | 8 | 1 (1 en), 3 (1 em + 1 en), 15, 21, 36, 69, 70 |
| F12 | 11 | 6, 10, 29, 43, 48, 61, 66, 68, 82, 90, 108 |
| F13 | 8 | 4, 6, 18, 38, 42, 64, 92, 121 |
| F14 | 35 | 20 (1 en), 33, 40 (2 em), 44, 46, 50, 53, 54, 66, 72, 93, 111, 115, 116, 117, 119, 132, 164, 186, 222, 228, 256, 258, 262, 266, 276, 333, 363, 369, 377, 381 (2 em), 391, 412 |
| F15 | 10 | 1 (1 en), 3 (1 em + 1 en), 18, 24, 71, 72, 73, 74, 75 |
| F16 | 13 | 4, 20, 33, 46, 59, 66, 72, 85, 100, 101, 104, 136, 137 |
| F17 | 8 | 1 (1 en), 3 (1 em + 1 en), 15, 21, 36, 69, 70 |
| F18 | 49 | 22 (1 en), 30, 32, 37 (2 em), 41, 43, 47, 50, 51, 63, 65, 69, 92, 94, 96, 97 (2 em), 98, 99, 100, 101, 102, 103, 112, 116, 117, 118 (2 em), 125, 130, 201, 215 (1 spaced hyphen), 229, 382, 410, 415, 421, 470, 476, 478, 486, 498, 503, 507, 511, 519, 523, 533 |
| F19 | 10 | 1 (1 en), 3 (1 em + 1 en), 18, 24, 71, 72, 73, 74, 75 |
| F20 | 26 | 4, 8, 29, 36, 40, 53, 56, 68, 71, 81, 96, 116, 135, 138 (2 em), 141, 150, 162, 177, 178, 179, 180, 181, 182, 183, 184 |
| F21 | 8 | 1 (1 en), 3 (1 em + 1 en), 15, 21, 36, 69, 70 |
| F22 | 58 | 21 (1 en), 39, 46 (2 em), 50, 52, 56, 59, 60, 72, 78, 84 (2 em), 101, 105, 106, 107, 108, 109, 113, 118, 123, 124, 125, 144, 208, 231, 240, 251, 266, 274, 279, 280, 285, 298, 301, 304, 307, 311, 313, 317, 319, 334, 339 (2 em), 344, 350, 356, 358, 396, 403, 408, 412, 413, 430, 431, 437, 455 |
| F23 | 10 | 1 (1 en), 3 (1 em + 1 en), 18, 24, 71, 72, 73, 74, 75 |
| F24 | 19 | 1, 24, 49, 67, 79, 91, 113, 128, 164, 191, 216, 259, 269, 273, 297, 320, 323, 328, 343 |
| F25 | 32 | 18 (2 em), 20, 34, 42, 59, 70, 96, 118, 119, 120, 122 (2 em), 123, 133, 134, 135, 136, 137, 138, 139, 140, 144, 145, 149, 150, 154, 155, 162, 167, 168, 178 |
| F26 | 7 | 4, 11, 44, 75, 98, 105, 128 |
| F28 | 8 | 1 (1 en), 3 (1 em + 1 en), 15, 21, 36, 69, 70 |
| F29 | 70 | 22 (1 en), 30 (1 en), 35 (2 em), 39, 41, 45, 48, 49, 61, 69, 75, 76, 78, 93, 97, 98, 99, 100, 101, 107, 113, 119, 120, 121, 131, 132, 133, 134, 156, 172, 188, 205 (2 em), 215, 273, 278, 279, 280, 281, 282, 287, 321, 325 (2 em), 326 (2 em), 327 (2 em), 328 (2 em), 329 (2 em), 330 (2 em), 331 (2 em), 332 (2 em), 333 (2 em), 334 (2 em), 340, 374, 376, 388, 392, 394, 404 |
| F30 | 10 | 1 (1 en), 3 (1 em + 1 en), 18, 24, 71, 72, 73, 74, 75 |
| F31 | 32 | 18 (2 em), 20, 34, 42, 59, 70, 96, 118, 119, 120, 122 (2 em), 123, 133, 134, 135, 136, 137, 138, 139, 140, 144, 145, 149, 150, 154, 155, 162, 167, 168, 178 |
| F32 | 8 | 1 (1 en), 3 (1 em + 1 en), 15, 21, 36, 69, 70 |
| F33 | 11 | 6, 10, 29, 43, 48, 61, 66, 68, 82, 90, 108 |
| F34 | 12 | 12, 25, 37, 49, 60, 85, 97, 103, 104, 112, 128, 129 |
| F35 | 48 | 21 (1 en), 29, 34 (2 em), 38, 40, 44, 47, 48, 60, 66, 72, 89, 93, 94, 95, 96, 97, 101, 106, 110, 111, 112, 119, 129, 182, 203, 207, 216, 239, 247, 258, 262, 264, 266, 268, 285, 293, 295, 306, 308, 313, 315, 327, 361, 377, 400, 418 |
| F36 | 10 | 1 (1 en), 3 (1 em + 1 en), 18, 24, 71, 72, 73, 74, 75 |
| F37 | 32 | 18 (2 em), 20, 34, 42, 59, 70, 96, 118, 119, 120, 122 (2 em), 123, 133, 134, 135, 136, 137, 138, 139, 140, 144, 145, 149, 150, 154, 155, 162, 167, 168, 178 |
| F38 | 11 | 20, 24, 30, 39, 54, 67, 80, 87, 93, 152, 155 |
| F40 | 8 | 1 (1 en), 3 (1 em + 1 en), 15, 21, 36, 69, 70 |
| F41 | 9 | 4, 7, 21, 41, 47, 74, 80, 100, 118 |

## 7. Claims for human verification

The 47 rows group related claims and repeated copies. A flag means a reader needs supporting evidence. It does not establish that a claim is false. I counted a dated source URL or a precise citation attached to the same worked example as local support. I retained weak attributions, unsupported estimates and company statements without nearby evidence. No source was opened for verification.

| Group | Files and lines | Claim and evidence to check |
| --- | --- | --- |
| 1 | F02 L81, F04 L108, F07 L296 | 75% directional accuracy, including the mandatory disclaimer. Request the evaluation, denominator, version and scoring method. |
| 2 | F07 L14 | Nine tests, 80.7% average and 65% to 94% spread on version 1.2. Missing results and scoring protocol. This does not establish the 75% statement for the current version. |
| 3 | F02 L11, L23, F04 L45 to L47, L63 to L71 | Supported clients allegedly load all shared rules while individual ZIP uploads omit them. Request dated installation tests for both paths. |
| 4 | F02 L27, L73, L75, L83 | Five minute start, better output from three competitors, differences by market and the benefit of a clean session need usage evidence. |
| 5 | F04 L3, L34 to L35, L153 to L158, L176 to L178 | Byline, roles, joint launch on 17 April 2026, ownership split and attribution requirements. Check the release record and agreement against F03. The licence confirms some rights but no launch date. |
| 6 | F04 L37, F07 L6, L20, L24, L244, L330 | README version and the claims of 10 rules and three additions need reconciliation. Rules 0 through 10 have 11 headings. L6 names four additions. |
| 7 | F04 L130 to L139, L145 | Extraction of 40 to 60 word answers, universal procurement checks, the claim that only three metrics matter, market search habits and a blanket guarantee against invention need evidence. |
| 8 | F04 L166, F05 L7, F27 and F39 L35, L42, L235 to L238, L325 to L327 | Single destination, 5 MB, no storage, five redirects, ports 80 and 443, validation on every connection and tool behavior. The method specifies controls but supplies no runtime evidence for the fallback. |
| 9 | F07 L5, L28 to L39 | 40 KB desktop read cap and reports of silent task loss. Check the software version and incident record. The 30 minute and two skill cutoffs are heuristics. |
| 10 | F07 L16, L38 to L39, L203, L205, L282, L326, L330 | Three to five minutes, 1,500 to 2,500 verification tokens, 500 to 1,000 log tokens, about 800 added characters, guaranteed repeatability and automatic weekly differences. Request traces. |
| 11 | F07 L57, L59, L309 | Claimed canonical trust address, hosting provider and previous URL validation results for named vendors. Request the original test logs and captures. |
| 12 | F07 L69 to L72, F09 L50, F14 L54, F18 L51, F22 L60, F29 L49, F35 L48 | Named services classified as primary sources, analyst firms and reputable press. Check entity type separately from the toolkit’s internal tier policy. |
| 13 | F07 L79 | Six low tier sources, two reseller relationships and omitted disclosures in Test 5. Verify the underlying citations. |
| 14 | F07 L100, L205, L311 | September 2025 Frankfurt residency launch and conflicting outputs in two Test 6 runs. Require provider documentation and test records. |
| 15 | F07 L102, L158, L205, L215, L311 | April 2025 rebrand, July 2025 acquisition, free tier, product attributes and reuse in three variants. Check both Test 7 runs and the announcements. |
| 16 | F07 L111 to L113, L122 to L128, L312 | Search provider rules for FAQ, HowTo and reviews, dates in August and late 2023, proposed substitutes and repeat failures in Tests 6, D and 9. Check primary guidance and logs. |
| 17 | F07 L141, L143, L313 | Vendor risk classification and historical test results for AI Act Article 6, Annex III, GDPR Articles 28, 30, 32, 33 and 2021 SCC Module 2. Legal identifiers are present. The applied company conclusions and test outputs lack evidence. |
| 18 | F07 L168, L173 to L174, L181 | Four weeks being sufficient for grading and a prior unsupported first grade prediction. The 30% lift in eight weeks is explicitly rejected, as is a first week forecast. |
| 19 | F07 L205 | Reported second run using 120% or more retention and the claim that a provider stopped reporting that metric. The text calls the number fabricated. Confirm the reporting history separately. |
| 20 | F07 L217, L219 | Two corporate transactions and a pricing example about a coding tool. Check original corporate notices and dated pricing. A suggested search query is not evidence. |
| 21 | F09 L48, F14 L52, F18 L49, F22 L58, F29 L47, F35 L46 | Default search and fetch availability in Claude Code. Confirm supported versions and account permissions. |
| 22 | F09 L212, L349, F14 L278, F18 L261, L423, F29 L217 | The public example company is described as having no customer, partner or endorsement relationship. Its website establishes product facts only. Confirm the relationship statement internally. |
| 23 | F09 L256, L296 to L298, L308 | First measurement in 60 to 90 minutes, later in 30 to 45, a five minute pack, batching speed and four tabs causing inconsistent data. Request timing trials. |
| 24 | F09 L277, L288 to L292, L383, L439, F13 L31 to L36, L58 | Prominence target below 2.0 and bands at 5%, 10%, 20% and 40%. Customer data is mentioned without a retrievable study, cohort, dates or method. Check the first year and Trust Centre expectations. |
| 25 | F09 L408, L425, L429, L437, L441, L443, F13 L115 to L119 | Index shifts after three months, historical availability, more than 50% dead prompts, four weeks or 16 measurements, three KPI limit, one engine leading, eight week decay and the five prompt swap rule. Separate policy from empirical support. |
| 26 | F13 L60 | Buyers usually reading only the first three suggestions needs behavior data. |
| 27 | F13 L88 to L92 | Weekly sampling of 25 prompts across four engines detecting a 5% change within two weeks. Request baseline, uncertainty and dependency assumptions. Daily and monthly cadence claims also lack tests. |
| 28 | F13 L99 to L106 | Popularity, B2B usage leadership, organic traffic overlap, growth by persona and indexing differences across the named engines. Request recent comparable data. |
| 29 | F10, F15, F19, F23, F30, F36 L18 | Recommended wording suggests improvement within 30 days after two edits. A 14 day guarantee is separately rejected. |
| 30 | F11, F17, F21, F28, F32, F40 L4, L19 to L21 | April 2026 persona research and 90 day pipeline expectations. A whitepaper and audit are named without a linked study. |
| 31 | F12 and F33 L12, L43, L61, L68, L83 | Effects on shortlists, hidden pricing killing deals, shorter sales cycles and universal EU disqualification. Verify the claims underlying the 4/5 and 5/5 recommendations. |
| 32 | F14 L4 to L6, L33, L168 to L170, F16 L4, L6, L29, L42, L55, L68, L100 to L106 | Six patterns said to dominate citations in four engines, extraction at 40 to 60 words, preference for 50 words, lists, honesty, separate patterns and one or two numeric anchors. Request a comparative sample. |
| 33 | F18 L30 to L32, L98 to L102, F20 L6 to L8, L28 to L30, L64, L180 | Procurement order, eight question completeness, invisibility after four omissions, leading trust signal, most common follow up, DPA prevalence, full coverage of Articles 28 and 30 and litigation frequency. |
| 34 | F18 L103, L106 to L107, L523, F20 L146 | August 2026 AI Act schedule, risk categories, procurement effects and sector requirements. Verify with applicable legal sources. |
| 35 | F18 L171, L347, L457, F20 L186, F22 L198, L312, F24 L224, L255, F35 L172 | Rich result eligibility, visible content matching, software workflow alternatives and review restrictions repeat internal guidance. Request current primary search and schema documentation. |
| 36 | F22 L39, L107, L286, L299, L302, L354, L402, L451 | Four source selection factors, 10 or more points in 30 minutes, treatment of generic bylines, extraction at four sentences, four to six prompts from a heading change, 30 minute versus two to three week fixes, causes of failed fixes and structural issues below 60. |
| 37 | F24 L1, L27 to L28, L52 to L53, L70 to L71, L94 to L95 | Twelve most common failures. First four estimates are 10 to 15 points in 30 minutes, a cap of five and one to four weeks, 5 to 15 points in ten minutes and ten points in 30 minutes. |
| 38 | F24 L131 to L132, L167 to L168, L194 to L195, L219 to L220 | Cases five to eight estimate 10 to 15 points in one to two hours and 5 to 10 points each in 15, 20 and 30 minutes. Check against the actual rubric. |
| 39 | F24 L262 to L263, L276 to L277, L300 to L301, L323 to L324 | Cases nine to twelve estimate 10 to 15, 10 and five points in 30, 30 and 20 minutes respectively, plus a score of zero for blocking and five minutes to several hours to fix it. |
| 40 | F24 L59 to L63, L322 to L345 | Framework rendering advice, relative speed and effort, crawler behavior, provider blocking and its claimed prevalence. Check current documentation and measurements. |
| 41 | F25, F31, F37 L28, L40 to L42, L46, L57 to L59 | Regional compliance leadership, 200 to 2,000 employees, automatic disqualification, accessibility and buyer norms. The 42%, 38% and 35% rates name Eurostat 2025 but lack an exact table. Confirm scope before reuse. |
| 42 | F25, F31, F37 L63, L70, L74 to L76, L80, L90 to L92, L96, L106 to L108 | French hosting and certification requirements, highest English search rate, southern adoption growth, language and price sensitivity. Check the assumptions behind the regional 4/5 and 5/5 ratings. |
| 43 | F25, F31, F37 L116 to L123, L139, L178 | Five market universality, AI Act query growth, absence of US subprocessor demand, paired certification demand, 2026 health data timing and regulated sector priority. |
| 44 | F26 L98, L139 to L143, F41 L94, L134 to L138, L156 | Most common gaps, citation and recommendation outcomes at 90, 75, 60 and 40 points, one or two fixes and one to two weeks to recover. Rubric thresholds alone cannot demonstrate outcomes. |
| 45 | F29 L107, L109, L151, L156, L258, L278 to L282, F34 L4, L77, L103 to L104, L120 to L129 | Regional superlatives and priorities, fewer than 30 candidates implying narrow scope, ten second verification, scoring within one point and expected distributions of about 25% to 30%, 35% to 40%, 25% to 30%, 5% to 10% and below 5%. Identify these as calibration targets. |
| 46 | F35 L93 to L94, L100, F38 L4 | 80% scoring 15 or less and 80% with zero honest constraints describe different groups. Check both denominators, six most common categories, grade movement and a five to ten point improvement in 20 minutes. |
| 47 | F35 L293, L323 | Two week monitoring advice versus F09 L443, a two week estimate for the first two changes and one week for the third. Request effort and measurement evidence. |

### How examples and numerical rules were treated

| Category | Locations and decision |
| --- | --- |
| Worked examples with adjacent sources | F04 L11 to L26, F14 L26 to L31 and F22 L27 to L35 supply a page and measurement date for the fetch, prices, weekly hours and GST. F27 and F39 L280 to L315 supply dates and URLs for two historical checks. Source availability and live values remain unverified. |
| Public company examples | F09 L214, F14 L280 to L288, F18 L265, L305, L425 to L437 and F29 L219 identify sources for category, certifications and subprocessor lists. F14 L327 and F18 L464 use April 2026 generation dates before the cited October 2026 reads. Clarify the sample chronology. |
| Explicit illustrations | F07 L87 to L93, L167 to L174, L193 to L195 and L228 to L238, F09 L214 to L254 and L314 to L390, F14 L226 to L270, F16 L8 to L94 and L123, F18 L388 to L408, F22 L268 to L392, F24 L6 and L193 to L209, F29 L219 to L271 and L290 to L319, F35 L242 to L357 and F38 L24 to L102 depict examples, placeholder values or rejected wording. The prices, volumes, calendar dates, scores, plan tiers, customer counts and service limits are not verified production figures. |
| Cited or procedural numbers | The six base references at L56 cite a source for the 20% statistic. Section numbers, version strings, contact details, legal identifiers, question counts, template sizes, scoring weights, timeouts, example status codes and calculation inputs are specifications unless the text predicts an outcome. F05 L3 gives a five day service target. F27 and F39 L48 to L78 define the fetch limits. |

## 8. Manifest and version checks

| Source | Finding |
| --- | --- |
| F00 L9 to L37 | One marketplace entry points to the correct folder. Name, display name and description match F06. No marketplace or entry version is declared, so there is no second manifest version to compare. |
| F06 L2 to L5 | Plugin version 1.6.0. Neither file declares an explicit list of individual skills. This is consistent with discovery under `skills/`. No manifest list comparison is possible. |
| F04 L78 to L90 and F08 L3 | Six names in each inventory match the six folders with a SKILL.md. No missing or extra skill was found. |
| F04 L37 versus F09 L18, F14 L17, F18 L19, F22 L18, F29 L19, F35 L18 | All six metadata versions are 1.4.0. README states 1.6 for both skills and plugin. The statement about skill versions conflicts with all six headers. |
| F07 L1 and F08 L74 | Shared principles 1.3 and plugin rules 1.1 have their own version scopes. They are separate from the plugin manifest. |

## 9. Report and proposed fixes

| Control | Result |
| --- | --- |
| Scope | The base tree was clean and stayed clean through the audit. The report is the sole proposed addition. |
| Evidence | All file numbers refer to the base. No skill text, examples, manifests, references or settings were changed. |
| Limits | Three interactive tests remain blocked. Private name clearance is limited to available records. No external content retrieval or live loader verification was performed. |

### Proposed fixes in priority order

1. Reconcile F04 L166 and F05 L7 with F07 L215 to L221 and F27 and F39 L325. Identify which connections and limits the runtime actually controls.
2. Request primary evidence for F02 L81, F04 L108, F07 L14 and L296, F13 L89, F35 L93 and F38 L4. Avoid distributing accuracy or detection promises without a documented basis.
3. Make F22 L145 to L196 and F35 L145 to L170 authoritative or point them to one rubric. Recalculate both worked examples. Clarify F09 L271 and F13 L28 to L36 so mentions, links and boundary scores have one interpretation.
4. Provide valid complete JSON at F18 L370 and L450 and F29 L316. Align the expected legal classification at F02 L62 with F18 L523. Rerun all three tests in a supported session.
5. Put scope exclusions from Section 8 into the five affected descriptions. Reconcile F18 L118 with L558 and distinguish audit, drafting and measurement requests.
6. Resolve the F04 L37 version statement against F06 and all six metadata blocks. Document automatic discovery and how the marketplace gets its version.
7. Clarify the 13 shorthand paths in section 5. F12 and F33 L3 name FITq, F20 L3 names the pack builder and F25, F31 and F37 L3 name the Trust Centre. These consumers have no local copies of the cited resources. Document how standalone uploads reach them.
8. Review every line in section 6 against owner style, starting with F07 and repeated references. Confirm the private name screen against a complete roster before publication.

## Command log

Command 1 ran in the parent workspace. All later commands ran in the requested checkout. Exit values are shell results. The report was assembled with a file patch. In memory operations included JSON parsing, line and word counting, path resolution, phrase extraction, matching, arithmetic and manual review. These operations and read only connector calls have no shell exit code.

| No. | Shell command | Exit | Result |
| --- | --- | --- | --- |
| 1 | `ls -Ad .git optise-helix-aeo-skills */optise-helix-aeo-skills` | 2 | The nested wildcard had no match. The requested checkout was found directly. |
| 2 | `git rev-parse --show-toplevel` | 0 | Confirmed repository root. |
| 3 | `git remote get-url origin` | 0 | Confirmed requested owner and repository. |
| 4 | `git status --short --branch` | 0 | Clean initial branch. |
| 5 | `git rev-parse HEAD` | 0 | Local base. |
| 6 | `git ls-remote --symref origin HEAD refs/heads/codex/release-check-optise-helix-aeo-skills-20261224` | 0 | Remote default head matched. Requested branch absent. |
| 7 | `git switch -c codex/release-check-optise-helix-aeo-skills-20261224 d4d4716fff0aa0b30e53377d522449917a378284` | 0 | Created from the pinned commit. |
| 8 | `git ls-files --stage` | 0 | Tracked inventory and modes. |
| 9 | `git rev-parse --is-shallow-repository` | 0 | Full history available. |
| 10 | `git log --format="DATE %cs" --name-only HEAD` | 0 | Path dates. |
| 11 | `python3 -c 'import json,pathlib,yaml; print(json.dumps({str(p):p.read_text() for p in pathlib.Path(".").rglob("*") if ".git" not in p.parts and p.is_file()}))'` | 0 | Shell succeeded. Output capture was truncated, so the first decode failed. |
| 12 | `python3 -c 'import json,pathlib; print(json.dumps({str(p):p.read_text() for p in pathlib.Path(".").rglob("*") if ".git" not in p.parts and p.is_file()},ensure_ascii=False))'` | 0 | Read all 42 files with Unicode preserved. |
| 13 | `command -v claude` | 1 | Claude launcher absent. |
| 14 | `python3 -c 'import pathlib,yaml,json; print(json.dumps({str(p):yaml.safe_load(p.read_text().split("---",2)[1]) for p in pathlib.Path("plugins").rglob("SKILL.md")}))'` | 0 | Parsed YAML using safe loading. |
| 15 | `command -v cowork` | 1 | Cowork launcher absent. |
| 16 | `git status --porcelain=v1 --untracked-files=all` | 0 | Clean after checks. |
| 17 | `git diff --exit-code HEAD --` | 0 | No tracked changes. |
| 18 | `git ls-remote --symref origin HEAD refs/heads/codex/release-check-optise-helix-aeo-skills-20261224` | 0 | Default head unchanged. Branch still absent. |
| 19 | `cat RELEASE-CHECK-20261224.md` | 0 | Read the report and compared it with the generated Markdown. |
| 20 | `git add -- RELEASE-CHECK-20261224.md` | 0 | Staged only the initial report. |
| 21 | `git diff --cached --check` | 0 | Completed. |
| 22 | `git diff --cached --name-status` | 0 | Only the report was added. Updated this log before final staging. |

### Delivery record

The committed file cannot contain the observed outcome of its own commit or push. The delivery reply records the actual exit codes for the following commands in order.

| No. | Command after report finalization |
| --- | --- |
| 23 | `git add -- RELEASE-CHECK-20261224.md` |
| 24 | `git diff --cached --check` |
| 25 | `git diff --cached --name-status` |
| 26 | `git commit -m "Record toolkit release checks for 20261224 [skip netlify] [skip ci]" -- RELEASE-CHECK-20261224.md` |
| 27 | `git log -1 --format="%H %P %s" --name-status` |
| 28 | `git push --no-follow-tags origin HEAD:refs/heads/codex/release-check-optise-helix-aeo-skills-20261224` |
| 29 | `git ls-remote origin refs/heads/codex/release-check-optise-helix-aeo-skills-20261224 refs/heads/master` |
| 30 | `git status --short --branch` |
