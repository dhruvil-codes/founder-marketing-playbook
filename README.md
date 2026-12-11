# Founder Marketing Playbook

Agent skills that help your coding agent plan how to get customers. They pick a two-channel stack for your budget, fix conversion leaks before you buy traffic, find outlier content formats, score X posts against X's open-source ranking weights, and apply the go-to-market patterns of recent YC companies.

Built by [@bydhruvil](https://x.com/bydhruvil). Researched with [Context.dev](https://www.context.dev) ([@getcontextdev](https://x.com/getcontextdev)).

## Install

```bash
npx skills add dhruvil-codes/founder-marketing-playbook
```

Works with Claude Code, Cursor, Codex, Factory Droid, and any agent that reads `SKILL.md` files.

## Skills

| Skill | What it does |
| :--- | :--- |
| [`founder-marketing-playbook`](skills/founder-marketing-playbook/SKILL.md) | Main entry point. Audits conversion leaks, picks your two-channel stack and budget, scores X drafts, and routes work to the other skills. |
| [`channel-stack-and-budget`](skills/channel-stack-and-budget/SKILL.md) | Pairs one fast channel with one compounding channel across 9 platforms, using real monthly cost bands from `$0` to `$30K`. |
| [`capture-bridge-and-cro`](skills/capture-bridge-and-cro/SKILL.md) | Fixes screen one before paid spend, swaps claims for raw proof, and moves rented feed views onto an owned email list. |
| [`outlier-content-engine`](skills/outlier-content-engine/SKILL.md) | Finds 5x+ outlier formats from small accounts and applies the 100/0 to 80/20 content split. |
| [`x-algorithm-post-scorer`](skills/x-algorithm-post-scorer/SKILL.md) | Scores and rewrites X posts and Articles against the live `xai-org/x-algorithm` weights and the small-account cold start lift. |
| [`yc-gtm-playbook`](skills/yc-gtm-playbook/SKILL.md) | First customers, founder-led sales, launches, and pricing, based on how YC companies from 2023 to 2026 batches actually got traction, plus the frameworks YC partners teach. |
| [`ai-marketing-os-setup`](skills/ai-marketing-os-setup/SKILL.md) | Scaffolds 7 business context files (`product.md` to `experiments.md`) from `templates/` and sets up a weekly metrics review. |

Each skill is self-contained. The ones that need data ship their own `data/` folder: synthesized founder case studies with source links, YC company go-to-market patterns, channel benchmarks, and X ranking weights.

## Try it

After installing, ask your agent:

> Read my repo and give me a 30-day two-channel plan for my current budget.

## Give your agent live web data

The research behind these skills ran on [Context.dev](https://www.context.dev), a web search, scraping, and brand data API built for AI agents. Add the hosted MCP server and your agent can check competitors, pricing pages, and live platform docs. Web search and scraping work with no API key.

```bash
claude mcp add --transport http --scope user context https://mcp.context.dev/mcp
```

Setup for other editors: [context.dev/mcp](https://www.context.dev/mcp)

## Credits

- YC frameworks: Y Combinator partners' public talks and essays, linked in `yc_gtm.json`
- X ranking weights: [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm)
- Frameworks credited: [@VibeMarketer_](https://x.com/VibeMarketer_), [@jakecoppen](https://x.com/jakecoppen), [@ryangrowthh](https://x.com/ryangrowthh), [@daki3crypto](https://x.com/daki3crypto), and the founders linked in each `stories.json` and `yc_gtm.json`

MIT License. See [LICENSE](LICENSE).
