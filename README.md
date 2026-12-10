![How to get customers? 100+ founder stories](charts/cover-how-to-get-customers-5x2.png)

# Founder Marketing Playbook

A practical, open-source 2026 marketing playbook, dataset, and Agent Skills repository for SaaS founders, indie builders, and coding agents.

Researched with [Context](https://context.dev) (`@getcontextdev`) by [`@bydhruvil`](https://x.com/bydhruvil).

## Install the Skills

Drop all 6 marketing skills into Claude Code, Cursor, Codex, or Factory Droid, then pair them with Corey Haines' 53 specialist marketing skills:

```bash
# 1. Install this repo's 6 empirical marketing skills (update <owner> once pushed)
npx skills add <owner>/founder-marketing-playbook

# 2. Pair with Corey Haines' 53 specialist execution skills
npx skills add coreyhaines31/marketingskills
```

Or copy `SKILL.md`, `skills/`, `data/`, and `context-template/` directly into your repository.

## Included Agent Skills (`skills/` + root `SKILL.md`)

| Skill | Path | What it does |
| :--- | :--- | :--- |
| **founder-marketing-playbook** | `skills/founder-marketing-playbook/SKILL.md` | Full orchestrator combining business context, conversion audit, 2-channel stack, outlier math, X post scoring, and routing to `coreyhaines31/marketingskills` |
| **channel-stack-and-budget** | `skills/channel-stack-and-budget/SKILL.md` | Matches your product and cash band (`$0` to `$30K/mo`) to 1 fast lever + 1 compounding engine across all 9 platforms (`Build / Partner / Pay / Acquire`) |
| **x-algorithm-post-scorer** | `skills/x-algorithm-post-scorer/SKILL.md` | Drafts and scores X posts and X Articles against live `xai-org/x-algorithm` weights, `<50K` Cold Start lift, and 1,209-post format multiples |
| **outlier-content-engine** | `skills/outlier-content-engine/SKILL.md` | Applies the Outlier Multiple rule (`0.9x` skip vs. `100x` copy) and `100/0 -> 80/20` split across TikTok, Reels, YouTube, and X |
| **capture-bridge-and-cro** | `skills/capture-bridge-and-cro/SKILL.md` | Audits onboarding leaks before ad spend, swaps generic claims for raw proof, and wires The Capture Bridge (Rented -> Free Resource -> Owned list) |
| **ai-marketing-os-setup** | `skills/ai-marketing-os-setup/SKILL.md` | Scaffolds the 7-file business context layer (`context-template/`) and Friday weekly CAC/LTV review loop |

## Starter Context Templates (`context-template/`)

Copy `context-template/` into your repo so your coding agent never starts from a blank chat:
- `product.md`, `customers.md`, `positioning.md`, `market.md`
- `brand.md`, `metrics.md`, `experiments.md`, `decisions.md`

## Dataset (`data/`)

- `data/stories.json`: Synthesized founder distribution case studies (channels, inflection points, tactics, mistakes, and public source links; zero paywalled text or raw transcripts)
- `data/stats.json`: Channel adoption shares, multi-channel stacking (`77.3%`), and X benchmarks
- `data/x_algorithm_and_formats.json`: Live `xai-org/x-algorithm` weights (Dec 2026) and 1,209-post format multiples

## All 16 Charts + Cover Banners (`svg/` & `charts/`)

Every chart ships as an XML-valid SVG with embedded `Geist` + `Geist Mono` WOFF2 fonts (`svg/`) and a matching 2x PNG (`charts/`):

- `cover-how-to-get-customers-5x2` (`2000x800` exact 5:2 X Article cover) & `cover-how-to-get-customers` (`2048x1152` 16:9 X post cover)
- `01-platform-adoption`: Multi-channel stacking (`77%`) & all channels
- `02-all-platforms`: All 9 platforms ranked with core winning tactics
- `03-marketing-pricing`: Real 2026 monthly cost bands (`$0` to `$30K/mo`)
- `04-speed-vs-compounding`: Time to first paying customer vs. 12-month compounding
- `05-achievable-outcomes`: Four documented revenue stages (`$0 -> $50K+ MRR`)
- `06-two-channel-stacks`: Four proven fast + compounding channel stacks
- `07-x-algorithm-weights`: Live `xai-org/x-algorithm` positive vs. negative weights
- `08-x-post-formats`: Empirical X post format multiples (`4.87x` to `0.80x`)
- `09-shortform-paid-engine`: Short-form video to purchase-optimized paid ads pipeline
- `10-seo-community-flywheel`: Reddit questions -> zero-signup free tool -> daily SEO guides
- `11-conversion-multipliers`: Activation & onboarding fixes that cut CAC in half
- `12-skill-dataset-workflow`: How `SKILL.md` + `data/` turn your repo into a marketing plan
- `13-four-ways-to-access`: Build, Partner, Pay, Acquire + the slow-and-rented trap
- `14-outlier-multiple-split`: Judge by outlier multiple (`0.9x` vs `100x`) + `100/0 -> 80/20` split
- `15-capture-bridge-and-proof`: The Capture Bridge (Rented -> Owned), raw proof, and X Cold Start lift
- `16-ai-marketing-os`: 3-layer AI Marketing OS (7-file context + this dataset skill + 53 `marketingskills`)

## Interactive Web App & Scripts

```bash
# Install dependencies and start dev server
npm install
npm run dev

# Build production bundle and lint against Lime rules
npm run build
npx eslint -c lime.eslint.config.mjs .

# Regenerate charts and cover banners
python scripts/generate_svgs.py
python scripts/generate_cover.py
python scripts/generate_cover_5x2.py
```

## Publishing Assets

- `X_ARTICLES.md`: Ready-to-publish X Articles with inline image cues and companion launch tweets
- `x-posts.md`: Six standalone copy-ready X posts paired with PNGs in `charts/`

## Credits & Sources

- Web research & brand tooling: [Context](https://context.dev) (`@getcontextdev`)
- Specialist execution skills: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT)
- Live X ranking weights: [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm)
- Frameworks synthesized & credited: `@VibeMarketer_` (4 ways to access, Capture Bridge, raw proof), `@jakecoppen` (Outlier Multiple & `100/0 -> 80/20`), `@ryangrowthh` (X Cold Start lift & `60/30/10`), `@daki3crypto` (7-file Marketing Engineer context layer), and the founders credited in `data/stories.json`.

## License

MIT. See [LICENSE](LICENSE).
