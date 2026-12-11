---
name: yc-gtm-playbook
description: "Plans first customers, founder-led sales, launches, and B2B pricing from how Y Combinator companies in 2023-2026 batches got traction and the frameworks YC partners teach. Use when a founder asks how to get first customers, how to launch (Launch HN, Show HN, Product Hunt, X, TikTok), how to run cold outreach or design partners, or how to price a pilot. Grounded in data/yc_gtm.json."
---

# YC go-to-market playbook

Read `data/yc_gtm.json` in this skill's folder before recommending anything. It has three parts:
- `companies`: YC companies from W23 to F26 batches, each with `segment`, `plays`, `tactics`, `outcome`, `evidence` (`measured` or `qualitative`), and `source_urls`
- `frameworks`: public frameworks from YC partners and the YC Startup Library, with `steps`, `when_to_use`, and `source_urls`
- `plays`: an index from each play type to the companies that used it

Rules:
- Cite outcomes only as the founders or press reported them, and link the source URL. If `evidence` is `qualitative`, say no measured result was found.
- Credit the framework author by name (for example, "Tom Blomfield's paid pilot model").
- Treat a YC company's result as a pattern to adapt, not a promise. Many of these companies also had YC's network and investor attention behind them.

## Step 1: Classify the product

Ask for or infer three things from the repo and the context files (`product.md`, `customers.md`):
1. **Buyer:** business (B2B), developer, or consumer (B2C)
2. **Stage:** no users, first users but no revenue, or paying customers
3. **Proof:** can a buyer see the value in a 60-second demo, or does it need a pilot on their own data?

## Step 2: Pick the primary play

| Buyer and proof | Primary play (`plays` key) | Frameworks to apply | Pattern examples |
| :--- | :--- | :--- | :--- |
| B2B, value needs proof | `founder_led_sales` + `pilots_and_pricing` | Alströmer first customers, Kolysh first 10, Blomfield sales playbook and pricing, Koomen enterprise sales | Campfire sold a Google Sheets prototype behind a login in its first month of YC and kept founder-led sales to `$1M` ARR. SimCare closed 30 institutional pilots in three weeks. |
| B2B, outbound heavy | `founder_led_sales` | Epstein cold email funnel | Coldreach reported a `3.8%` reply rate on signal-referencing emails. Hyperbound's founders sent 25,000 LinkedIn messages and ran over 2,000 interviews before their first sales hire. |
| B2B, replaces human labor | `forward_deployed_and_services` | Forward-deployed engineering, AI-native services pricing | InstaAgent reported a `$1M` run rate in 10 months. Zarna's founders worked as embedded engineers at a PE firm before YC. |
| Developer tool | `open_source_distribution` + `community_launches` | Launch HN guidance, Manalac launch into communities | Infisical went from about 90 to 3,000 GitHub stars in two months via subreddits and Show HN. Browser Use and Mastra grew through HN and X launches. Resend paired open source with a steady content and changelog cadence. |
| Consumer, visual product | `launch_video_and_x` + `short_form_and_creators` | Farza launch videos, Kathryn Cross pre-launch short-form community | Candle reached 300,000 users in six months with intern-run TikTok. BiteSight drove 100,000+ users from a viral TikTok. Emergent used influencer invite codes. |
| Any, demand before access | `waitlist_and_referrals` | Manalac silent launch, staged asks, referral waitlist | Envelope Money reported nearly 1,000 waitlist signups within 24 hours of one Reddit post. |
| Any, shareable output | `free_tool_or_viral_app` | Manalac launch again and again | Wordware's Twitter personality app reported 272,000 registrations and `$100K` in seven days. General Legal offered a free first contract review. |
| B2B, founder has a voice | `founder_content_engine` | Farza launch videos | Memory Store reported 90 demo calls and 3x revenue in two weeks from one launch video. Lantern AI built on founder LinkedIn content. |

Pick one primary play. Add a second only if it feeds the first (for example, a launch video that drives demo calls for founder-led sales). Look up every company in the `plays` index for that key and pick the two closest to the user's product by `category` and `segment`.

## Step 3: Build the first customer list (B2B and developer tools)

Follow Gustaf Alströmer's sequence: list, contact, demo, price, learn.
1. **List:** 50 named prospects who feel the problem today. Start with communities and networks the founder already belongs to.
2. **Contact:** Max Kolysh's approach. Send a useful, tailored deliverable first (a teardown, a short audit, a sample output on their data), then ask for a meeting. For cold email, use Aaron Epstein's funnel: work backward from the customer's goal, send from the founder's own name, one call to action.
3. **Demo and pilot:** Tom Blomfield's sales playbook. Quantify the value in the buyer's numbers, scope a 2 to 4 week paid pilot with a clear success metric, cut time to first value, and convert the pilot to a recurring contract.
4. **Price:** Blomfield's B2B pricing. Anchor near one third of the value delivered, offer annual terms with a money-back guarantee instead of discounts, and avoid price wars by owning a narrow niche.
5. **Learn:** Michael Seibel and Dalton Caldwell, spend time with users. Log every objection in `customers.md`.

## Step 4: Plan the launch as a sequence

Kat Mañalac's rule: launch again and again, not once.
1. **Silent launch:** a basic page with a waitlist or a signup on day one, before the product is polished.
2. **Communities you already belong to:** friends, alumni groups, subreddits, Discords. Ask for feedback, not upvotes.
3. **Staged asks:** referral waitlist or invite codes to control access after a surge.
4. **Public launches:** Show HN or Launch HN for technical products (follow the Launch HN guidance: neutral factual title, the founders' backstory, what is different, and no signup wall on launch day). Product Hunt and X for visual products.
5. **Launch video:** Farza's approach. Open with the hook, show the product working within seconds, try one video a day for 30 days, and judge each video by signups or demo calls, not views.
6. **Relaunch:** every major feature is a new launch. Schedule the next one before this one ends.

## Step 5: Check retention before scaling

Gustaf Alströmer: measure retention first. Only add paid channels or a second play after a cohort keeps using the product. Hand off channel and budget choices to the `channel-stack-and-budget` skill and conversion fixes to `capture-bridge-and-cro`.

If the Context.dev MCP server is connected, check the live web before finalizing: competitor launch posts on Hacker News and Product Hunt, the subreddits and Discords where the buyer is active, and competitor pricing pages.

## Output format

Return a concise plan:
1. Buyer, stage, and proof classification
2. Primary play and why, with two YC company patterns from `data/yc_gtm.json` (outcome as reported, source link)
3. First customer plan: the list source, the first outreach message, and the pilot offer with a price
4. Launch sequence with dates for the next 30 days
5. The one retention metric to watch before scaling, and which skill in this pack to run next
