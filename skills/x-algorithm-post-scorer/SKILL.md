---
name: x-algorithm-post-scorer
description: "Drafts, rewrites, and scores X posts and X Articles against live xai-org/x-algorithm weights (Dec 2026), the <50K Cold Start lift, 60/30/10 funnel balance, and 1,209 build-in-public format multiples from data/x_algorithm_and_formats.json."
---

# X Algorithm Post & Article Scorer

Always read `data/x_algorithm_and_formats.json` in this skill's folder before scoring.

## Live `xai-org/x-algorithm` Weights (Dec 2026)
- **Positive:** Share via copy link (`+20.0`), Reply to mutual follow (`+20.0` = `+5.0` base + `+15.0` mutual boost), Reply / Quote / DM share (`+5.0`), Follow (`+4.0`), General share (`+2.12`), Repost (`+1.0`), Like (`+0.71`), Click dwell (`+0.385` continuous).
- **Negative:** Block (`-31.2`), Not interested (`-55.7`), Mute (`-58.8`), Report (`-234.0`).
- **Anti-gaming (`scoring.rs`):** Direct navigation links from engagement pods carry **0 ranking weight**.
- **Cold Start Small Account Boost:** Accounts with `<50K` followers, `<200` views, and posts `<2 hours` old get lifted toward **Slot 15** in viewers' For You feeds. Stay active in replies during the first 2 hours.

## Empirical Format Multiples (1,209 Build-in-Public Posts)
- **System map / architecture diagram:** `4.87x` median (targets `+20.0` copy-link share)
- **Launch post + 25-45s zoomed demo starting on the outcome:** `2.62x`
- **Reply-gate backed by a real repo, tool, or dataset:** `2.03x`
- **Save-list / folder tree:** `1.66x` (`1.84%` bookmark rate, best weekly staple)
- **Avoid:** Bare standalone questions (`0.80x`), quote-tweet commentary (`-25%`), and bare leading-number openers (`0%` of 10x outliers).
- **Length & timing:** `140-280` chars leads engagement (`1.54%`); `>280` chars leads outlier reach (`+36%`). Thursday holds `25.6%` of 10x outliers.
- **Funnel mix (`60/30/10`):** `60-70%` top-of-funnel reach, `~30%` middle-of-funnel proof and X Articles, `~10%` bottom-of-funnel offers.

## X Article Formatting Rules (`help.x.com/en/using-x/articles`)
- Cover image MUST be **`5:2` aspect ratio (`2000 x 800 px`)** with text/logos kept clear of top/bottom edges.
- Use 2 to 4 line paragraphs, bold key takeaways, subheadings every 3 to 5 paragraphs, and single-level bullet lists.
- Never put an external URL inside the main promo tweet body if a native chart or X Article link can hold dwell; move secondary links to the first reply.

## Scoring Output
Score any draft from `0` to `100`, name the primary target signal (`+20.0` copy-link share, `+20.0` mutual reply, or dwell), flag every opener/length/format penalty, and rewrite a sharper version immediately.
