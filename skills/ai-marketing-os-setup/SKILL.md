---
name: ai-marketing-os-setup
description: "Scaffolds the 3-layer AI Marketing Operating System inside any repo: 7 portable business context Markdown files (+ decisions.md), our empirical founder-marketing-playbook skill & dataset, Corey Haines' 53 specialist marketingskills, and a Friday weekly metrics review loop."
---

# AI Marketing Operating System Setup

Use this skill when a founder wants their coding agent (Claude Code, Cursor, Codex, or Factory Droid) to operate as a compounding Marketing Engineer instead of generating generic one-off prompts.

## Layer 1: 7-File Business Context (+ Decision Log)
Create a `marketing/` (or `context/`) folder in the project repo, copying the starter files from this skill's `templates/` folder:
1. `product.md` — features, pricing, limitations, core differentiator
2. `customers.md` — exact ICP, pains, objections, current alternatives, exact buyer quotes
3. `positioning.md` — category owned and `product/skills x growing niche = pocket`
4. `market.md` — competitors, gaps, active communities, partner targets
5. `brand.md` — voice rules, words to avoid, examples liked and rejected
6. `metrics.md` — CAC, LTV, activation rate, retention, payback period, top channels
7. `experiments.md` — active tests, hypotheses, results, winners, kills
8. `decisions.md` — log of *why* campaigns, channels, or copy angles were approved or rejected

## Layer 2: Empirical Decision Layer (founder-marketing-playbook skills)
Install the six skills from this repo (`npx skills add dhruvil-codes/founder-marketing-playbook`). The bundled `data/` folders (`stats.json`, `stories.json`, `x_algorithm_and_formats.json`) ground every plan in documented founder benchmarks, `$0-$30K/mo` pricing bands, outlier multiple rules, and live `xai-org/x-algorithm` weights.

## Layer 3: 53 Specialist Execution Skills
Install Corey Haines' MIT-licensed library in one command:

```bash
npx skills add coreyhaines31/marketingskills
```

Route specialist tasks to the right module:
- CRO & retention: `cro`, `signup`, `onboarding`, `paywalls`, `churn-prevention`
- Search & ASO: `seo-audit`, `ai-seo`, `programmatic-seo`, `aso`, `free-tools`
- Copy & outbound: `copywriting`, `copy-editing`, `cold-email`, `emails`
- Paid & measurement: `ads`, `ad-creative`, `ab-testing`, `analytics`, `attribution`
- GTM & launch: `launch`, `pricing`, `competitors`, `directory-submissions`, `co-marketing`

## The Friday Weekly Loop (20 Minutes)
1. Pull real numbers (signups, activation %, CAC, LTV, top 3 posts/pages).
2. Update `metrics.md` and mark passed/failed bets in `experiments.md`.
3. Log 1-line reasons for any killed ideas in `decisions.md`.
4. Ask your agent to draft next week's assets directly from the updated context.
