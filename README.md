![How to get customers? 100+ founder stories](charts/cover-how-to-get-customers-5x2.png)

# Founder Marketing Playbook

Open-source marketing playbook, founder dataset, 16 diagrams, and 6 Agent Skills built from 100+ founder stories (YC, Starter Story, r/SaaS) and live X ranking weights.

Built by [`@bydhruvil`](https://x.com/bydhruvil) with [Context.dev](https://www.context.dev) (`@getcontextdev`).

---

## Quick Start (3 Commands)

Wire the complete 3-layer AI Marketing OS into Claude Code, Cursor, Codex, or Factory Droid:

```bash
# 1. Install this repo's 6 empirical marketing skills
npx skills add dhruvil-codes/founder-marketing-playbook

# 2. Pair with Corey Haines' 53 specialist execution skills
npx skills add coreyhaines31/marketingskills

# 3. Give your agent live web search, scraping, and brand intel via Context.dev MCP
claude mcp add --transport http --scope user context https://mcp.context.dev/mcp
```

Then copy `context-template/` into your project so your agent reads your product, customers, and metrics before drafting a single campaign.

---

## Included Skills (`skills/`)

| Skill | Purpose |
| :--- | :--- |
| [`founder-marketing-playbook`](skills/founder-marketing-playbook/SKILL.md) | Full orchestrator: audits onboarding leaks, picks your 2-channel stack and budget, scores X drafts, and routes execution to `marketingskills` |
| [`channel-stack-and-budget`](skills/channel-stack-and-budget/SKILL.md) | Matches your product to 1 fast + 1 compounding channel across all 9 platforms using real `$0` to `$30K/mo` cost bands |
| [`x-algorithm-post-scorer`](skills/x-algorithm-post-scorer/SKILL.md) | Scores and rewrites X posts and X Articles against live `xai-org/x-algorithm` weights, `<50K` Cold Start lift, and 1,209-post format multiples |
| [`outlier-content-engine`](skills/outlier-content-engine/SKILL.md) | Finds `5x+` small-account outlier structures (`0.9x` skip vs. `100x` copy) and applies the `100/0 -> 80/20` content split |
| [`capture-bridge-and-cro`](skills/capture-bridge-and-cro/SKILL.md) | Fixes screen-one activation before paid spend, swaps claims for raw proof, and wires The Capture Bridge (Rented -> Owned) |
| [`ai-marketing-os-setup`](skills/ai-marketing-os-setup/SKILL.md) | Scaffolds the 7-file business context layer (`context-template/`) and Friday weekly CAC/LTV review loop |

---

## Repository Map

| Path | What is inside |
| :--- | :--- |
| `skills/` & `SKILL.md` | 6 installable Agent Skills (root `SKILL.md` + modular `skills/*/SKILL.md`) |
| `context-template/` | 8 starter Markdown files (`product.md`, `customers.md`, `positioning.md`, `market.md`, `brand.md`, `metrics.md`, `experiments.md`, `decisions.md`) |
| `data/` | Synthesized founder case studies (`stories.json`), channel benchmarks (`stats.json`), and live X algorithm weights (`x_algorithm_and_formats.json`) |
| `charts/` & `svg/` | 16 editorial Lime + embedded-Geist diagrams (`01` to `16`) plus `5:2` and `16:9` covers as 2x PNGs and XML-valid SVGs |
| `X_ARTICLES.md` & `x-posts.md` | Ready-to-publish X Articles and copy-ready posts mapped to `charts/` |
| `src/` | Interactive Lime web app (platform explorer, pricing ladder, 16-SVG gallery, live X post scorer) |

<details>
<summary><strong>View all 16 charts + 2 cover banners (<code>charts/</code> &amp; <code>svg/</code>)</strong></summary>

- `cover-how-to-get-customers-5x2` (`2000x800` exact 5:2 X Article cover) & `cover-how-to-get-customers` (`2048x1152` 16:9 cover)
- `01-platform-adoption`: Multi-channel stacking (`77%`) and all channels
- `02-all-platforms`: All 9 platforms ranked with core winning tactics
- `03-marketing-pricing`: Real 2026 monthly cost bands (`$0` to `$30K/mo`)
- `04-speed-vs-compounding`: Time to first customer vs. 12-month compounding
- `05-achievable-outcomes`: Four documented revenue stages (`$0 -> $50K+ MRR`)
- `06-two-channel-stacks`: Four proven fast + compounding channel stacks
- `07-x-algorithm-weights`: Live `xai-org/x-algorithm` positive vs. negative weights
- `08-x-post-formats`: Empirical X post format multiples (`4.87x` to `0.80x`)
- `09-shortform-paid-engine`: Short-form video to purchase-optimized paid ads
- `10-seo-community-flywheel`: Reddit questions -> zero-signup free tool -> daily SEO guides
- `11-conversion-multipliers`: Activation and onboarding fixes that cut CAC in half
- `12-skill-dataset-workflow`: How `SKILL.md` + `data/` turn a repo into a marketing plan
- `13-four-ways-to-access`: Build, Partner, Pay, Acquire + avoiding Slow & Rented
- `14-outlier-multiple-split`: Outlier multiple math (`0.9x` vs. `100x`) + `100/0 -> 80/20`
- `15-capture-bridge-and-proof`: The Capture Bridge, raw proof, and X Cold Start lift
- `16-ai-marketing-os`: 3-layer AI Marketing OS (7-file context + dataset skill + 53 `marketingskills`)

</details>

---

## Run Locally

```bash
npm install && npm run dev          # Interactive Lime web app
npm run build                       # Production build
npx eslint -c lime.eslint.config.mjs .
```

---

## Give Your Marketing Agent Live Web Data with Context.dev

Every benchmark, competitor check, brand logo lookup, and live X spec check in this playbook was powered by **[Context.dev](https://www.context.dev)**, the web scraping, search, and brand intelligence API built for AI agents.

- **Works with zero setup:** `web-search` and `web-scrape` run with **no API key and no account** right after adding the hosted MCP server (`https://mcp.context.dev/mcp`).
- **One API for growth research:** Scrape any competitor page to LLM-ready Markdown or typed JSON, run batch crawls up to 100,000 URLs, retrieve brand assets, search people and news, and set up recurring monitors for competitor pricing or positioning changes.
- **Free developer tier:** 1,000 credits/month with no credit card required.

Try it right now with no API key:

```bash
curl -X POST https://api.context.dev/v1/web/search \
  -H "Content-Type: application/json" \
  -d '{"query": "best B2B SaaS onboarding examples 2026"}'
```

- **MCP Setup (Claude Code, Cursor, Codex, VS Code, Windsurf):** [context.dev/mcp](https://www.context.dev/mcp)
- **Free Account (1,000 credits/mo):** [context.dev/signup](https://www.context.dev/signup)
- **Agent-Ready Docs:** [context.dev/llms.txt](https://www.context.dev/llms.txt)

---

## Credits & License

- Research infrastructure & brand API: [Context.dev](https://www.context.dev) (`@getcontextdev`)
- Specialist marketing skills: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT)
- Live X ranking weights: [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm)
- Frameworks synthesized & credited: `@VibeMarketer_`, `@jakecoppen`, `@ryangrowthh`, `@daki3crypto`, and the founders linked in `data/stories.json`.

MIT License. See [LICENSE](LICENSE).
