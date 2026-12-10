export type PlatformKey =
  | 'reddit'
  | 'x'
  | 'short-form'
  | 'paid-ads'
  | 'seo-tools'
  | 'youtube'
  | 'creators'
  | 'outreach'
  | 'marketplaces';

export interface PlatformPlaybook {
  key: PlatformKey;
  label: string;
  shortLabel: string;
  adoptionPct: number;
  speed: string;
  monthlyCost: string;
  bestFor: string;
  tactics: string[];
  outcomes: string;
  avoid: string;
}

export interface ChartAsset {
  id: string;
  title: string;
  caption: string;
  svgPath: string;
  pngFile: string;
  category: 'Platforms' | 'Pricing & outcomes' | 'X mechanics' | 'Playbooks & skill';
}

export interface PricingTier {
  method: string;
  monthlyCost: string;
  timeOrSetup: string;
  whenToUse: string;
  realBenchmark: string;
}

export interface AlgorithmSignal {
  signal: string;
  weight: number;
  direction: 'positive' | 'negative';
  note: string;
}

export interface XArticleItem {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  coverChart: string;
  readTime: string;
  promoTweet: string;
  body: string;
}

export interface LaunchPost {
  title: string;
  attach: string;
  body: string;
}

export interface MarketingOsLayer {
  layer: string;
  name: string;
  source: string;
  role: string;
  items: string[];
}

export const MARKETINGSKILLS_INSTALL_CMD = 'npx skills add coreyhaines31/marketingskills';

export const CHART_ASSETS: ChartAsset[] = [
  {
    id: '01',
    title: 'Where founders actually get customers',
    caption: 'Multi-channel adoption (77%) alongside every major acquisition channel.',
    svgPath: './svg/01-platform-adoption.svg',
    pngFile: 'charts/01-platform-adoption.png',
    category: 'Platforms',
  },
  {
    id: '02',
    title: 'Every major platform has a repeatable playbook',
    caption: 'Full 9-channel adoption ranking paired with the winning tactic on each platform.',
    svgPath: './svg/02-all-platforms.svg',
    pngFile: 'charts/02-all-platforms.png',
    category: 'Platforms',
  },
  {
    id: '03',
    title: 'What marketing actually costs in 2026',
    caption: 'Real monthly cash ranges from $0 organic execution to $30K/mo paid creative scale.',
    svgPath: './svg/03-marketing-pricing.svg',
    pngFile: 'charts/03-marketing-pricing.png',
    category: 'Pricing & outcomes',
  },
  {
    id: '04',
    title: 'Speed vs. compounding across every channel',
    caption: 'Time to first paying customer plotted against 12-month compounding durability.',
    svgPath: './svg/04-speed-vs-compounding.svg',
    pngFile: 'charts/04-speed-vs-compounding.png',
    category: 'Pricing & outcomes',
  },
  {
    id: '05',
    title: 'What you can actually achieve at each stage',
    caption: 'Documented revenue milestones from $0 -> $1K MRR through $50K+ MRR.',
    svgPath: './svg/05-achievable-outcomes.svg',
    pngFile: 'charts/05-achievable-outcomes.png',
    category: 'Pricing & outcomes',
  },
  {
    id: '06',
    title: 'How 77% of growing startups pair two channels',
    caption: 'Four proven stacks pairing one fast-feedback lever with one compounding engine.',
    svgPath: './svg/06-two-channel-stacks.svg',
    pngFile: 'charts/06-two-channel-stacks.png',
    category: 'Playbooks & skill',
  },
  {
    id: '07',
    title: "How X's open-source algorithm scores posts",
    caption: 'Positive weights vs. negative penalties from xai-org/x-algorithm (Dec 2026).',
    svgPath: './svg/07-x-algorithm-weights.svg',
    pngFile: 'charts/07-x-algorithm-weights.png',
    category: 'X mechanics',
  },
  {
    id: '08',
    title: 'Which X post formats earn outlier reach',
    caption: 'Empirical engagement multiples across 1,209 build-in-public posts.',
    svgPath: './svg/08-x-post-formats.svg',
    pngFile: 'charts/08-x-post-formats.png',
    category: 'X mechanics',
  },
  {
    id: '09',
    title: 'How short-form video feeds predictable paid ads',
    caption: 'Four-stage funnel from $0 organic hook tests to purchase-optimized paid scale.',
    svgPath: './svg/09-shortform-paid-engine.svg',
    pngFile: 'charts/09-shortform-paid-engine.png',
    category: 'Playbooks & skill',
  },
  {
    id: '10',
    title: 'The Reddit, free tool, and SEO compounding loop',
    caption: 'Turning repeated community questions into zero-signup utilities and search traffic.',
    svgPath: './svg/10-seo-community-flywheel.svg',
    pngFile: 'charts/10-seo-community-flywheel.png',
    category: 'Playbooks & skill',
  },
  {
    id: '11',
    title: 'Conversion tweaks that multiply every channel',
    caption: 'Four real activation and onboarding changes that cut CAC in half.',
    svgPath: './svg/11-conversion-multipliers.svg',
    pngFile: 'charts/11-conversion-multipliers.png',
    category: 'Pricing & outcomes',
  },
  {
    id: '12',
    title: 'How the open-source skill and dataset help you',
    caption: 'Drop SKILL.md and data/ into any AI coding agent to generate a tailored plan.',
    svgPath: './svg/12-skill-dataset-workflow.svg',
    pngFile: 'charts/12-skill-dataset-workflow.png',
    category: 'Playbooks & skill',
  },
  {
    id: '13',
    title: 'There are only 4 ways into any distribution channel',
    caption: 'Build, Partner, Pay, or Acquire (and how to avoid the slow-and-rented trap).',
    svgPath: './svg/13-four-ways-to-access.svg',
    pngFile: 'charts/13-four-ways-to-access.png',
    category: 'Platforms',
  },
  {
    id: '14',
    title: 'How to find viral formats before everyone copies them',
    caption: 'Outlier multiple math (0.9x skip vs. 100x copy) and the 100/0 -> 80/20 content split.',
    svgPath: './svg/14-outlier-multiple-split.svg',
    pngFile: 'charts/14-outlier-multiple-split.png',
    category: 'Playbooks & skill',
  },
  {
    id: '15',
    title: 'Turn rented attention into trust and owned distribution',
    caption: 'The Capture Bridge, raw proof over polished ads, and X Cold Start + 60/30/10 funnel.',
    svgPath: './svg/15-capture-bridge-and-proof.svg',
    pngFile: 'charts/15-capture-bridge-and-proof.png',
    category: 'X mechanics',
  },
  {
    id: '16',
    title: 'The complete AI marketing operating system',
    caption: '7-file business context + our empirical SKILL.md & dataset + Corey Haines 53 marketingskills.',
    svgPath: './svg/16-ai-marketing-os.svg',
    pngFile: 'charts/16-ai-marketing-os.png',
    category: 'Playbooks & skill',
  },
];

export const PLATFORM_PLAYBOOKS: PlatformPlaybook[] = [
  {
    key: 'reddit',
    label: 'Reddit & communities',
    shortLabel: 'Reddit',
    adoptionPct: 45,
    speed: 'Days 1 to 7',
    monthlyCost: '$0 cash (5 to 8 hrs/wk)',
    bestFor: 'Finding first testers, validating exact buyer language, and capturing high-intent threads.',
    tactics: [
      'Set keyword alerts for people asking for alternatives to incumbents and answer thoroughly.',
      'Recruit early testers inside competitor subreddits before spending a dollar on ads.',
      'Share transparent teardowns or launch demos only in subreddits that welcome maker posts.',
    ],
    outcomes: 'First 50 testers in a week (Levla -> $20K/mo), $1.2K MRR in 6 weeks (Leeddit), $17K/mo via breakdown posts (App Alchemy).',
    avoid: 'Dropping raw promo links from brand-new accounts with zero karma.',
  },
  {
    key: 'x',
    label: 'X / Build in public',
    shortLabel: 'X',
    adoptionPct: 34,
    speed: 'Weeks 1 to 4',
    monthlyCost: '$0 cash ($8/mo optional Premium)',
    bestFor: 'Fast founder feedback, peer network compounding, and shareable technical or product demos.',
    tactics: [
      'Ship architecture diagrams and system maps (4.87x median) built for +20.0 copy-link shares.',
      'Win the first 2 hours (<50K Cold Start lift to ~Slot 15) and leave 10 daily mutual replies (+20.0).',
      'Run a 60/30/10 TOF/MOF/BOF content mix and point your bio + pinned post to a free resource bridge.',
    ],
    outcomes: 'First 10 to 50 paying users in 30 days, $2K to $15K MRR organic bases (VGola, State Shift, Buildpad #4 PH).',
    avoid: 'Engagement pods (0 weight in scoring.rs), bare questions (0.80x), and bare leading-number hooks (0% of 10x outliers).',
  },
  {
    key: 'short-form',
    label: 'Short-form video',
    shortLabel: 'TikTok/Reels',
    adoptionPct: 30,
    speed: 'Days 3 to 14',
    monthlyCost: '$0 DIY · $200 to $1.5K/mo VA or creator',
    bestFor: 'Rapid hook testing, visual consumer apps, and discovering winning creatives before buying ads.',
    tactics: [
      'Use outlier multiples (5x+ on small accounts) with a 100/0 -> 80/20 split instead of guessing from scratch.',
      'Publish 2 to 3 daily TikTok/Reels slideshows or 20 to 30s clips, then hire a slideshow VA ($200 to $500/mo) for winners.',
      'Graduate only your highest-converting organic clips into paid UGC or creator retainers.',
    ],
    outcomes: '20K downloads in 30d at $0 ad spend (Scratch AI), $20K -> $50K/mo via UGC (Stacker), $160K/mo at scale (Symmetry).',
    avoid: 'Copying big accounts by raw views (0.9x) or filming hundreds of clips with zero proven hook structure.',
  },
  {
    key: 'paid-ads',
    label: 'Paid ads',
    shortLabel: 'Paid ads',
    adoptionPct: 27,
    speed: '24 to 72 hours',
    monthlyCost: '$3K to $6K/mo test · $20K to $30K/mo scale',
    bestFor: 'Predictable revenue scaling once onboarding, pricing, and organic hooks already convert.',
    tactics: [
      'Optimize campaigns strictly for purchase events or qualified signups, never awareness or clicks.',
      'Test with at least $100 to $200/day so the ad algorithm exits learning cleanly.',
      'On Apple Search Ads, disable Search Match and bid directly on exact competitor app names.',
    ],
    outcomes: 'Doubled MRR in 30 days (Picmim), $10K -> $30K/mo (Excel Exercises), $117K in 28 days (Wrestle AI), $130K+ in under 4 months (GetEbook.ai).',
    avoid: 'Running paid ads before fixing onboarding leaks or without weekly creative refresh variations.',
  },
  {
    key: 'seo-tools',
    label: 'SEO & free tools',
    shortLabel: 'SEO & tools',
    adoptionPct: 27,
    speed: '3 to 6 months',
    monthlyCost: '$0 DIY · $1K to $3K/mo writers at scale',
    bestFor: 'Evergreen high-intent search traffic with near-zero ongoing acquisition cost.',
    tactics: [
      'Launch a zero-signup free micro-tool titled with exact search queries (e.g., "free stem splitter").',
      'Check Keyword Planner and Search Console every morning for high-impression gaps and publish daily guides.',
      'Mine repeated Reddit questions and turn every pain point into a focused landing page.',
    ],
    outcomes: '3K -> 30K monthly signups (Soundboost $38K MRR), 590K clicks/yr (Pep IQ $14K MRR), $41K/mo with daily guides (Vaultaire).',
    avoid: 'Publishing generic AI blog filler instead of utilities and specific problem-solving guides.',
  },
  {
    key: 'youtube',
    label: 'YouTube & long-form',
    shortLabel: 'YouTube',
    adoptionPct: 24,
    speed: '2 to 4 months',
    monthlyCost: '$0 to $300/mo',
    bestFor: 'High-trust product walkthroughs that rank in both YouTube search and Google for years.',
    tactics: [
      'Run a dedicated product channel answering exact "how to do X" searches with clean screen walkthroughs.',
      'Leave genuinely useful comments on Reddit and forums so niche YouTubers discover and review your tool organically.',
      'Pair every YouTube tutorial with a companion blog guide and direct trial link.',
    ],
    outcomes: 'Single unsolicited creator video drove 12 paying users overnight (Mentiohunt); $2K to $30K MRR recurring inbound (Magic Slides, Voicy, Leadmore AI).',
    avoid: 'Over-editing cinema trailers instead of clear 4-minute tutorials solving one exact job.',
  },
  {
    key: 'creators',
    label: 'Creators & affiliates',
    shortLabel: 'Creators',
    adoptionPct: 23,
    speed: '1 to 3 weeks',
    monthlyCost: '$0 upfront (20-50% rev-share) or $500-$1.5K/mo',
    bestFor: 'Borrowing built-in trust inside tight niches without large upfront media budgets.',
    tactics: [
      'Go deep with 5 to 10 niche micro-creators instead of blowing budget on one broad celebrity.',
      'Run The Partner Test: would they still mention you if you stopped emailing them tomorrow?',
      'Start with collab posts, then move proven partners to 20% to 50% revenue share or equity.',
    ],
    outcomes: '$10K to $40K/mo from focused creator rosters (AbMaxx, State Shift, Wrestle AI early growth).',
    avoid: 'Paying flat upfront fees to generic creators with no connection to your buyer niche.',
  },
  {
    key: 'outreach',
    label: 'LinkedIn & outreach',
    shortLabel: 'Outreach',
    adoptionPct: 17,
    speed: 'Day 1',
    monthlyCost: '$0 to $150/mo',
    bestFor: 'Closing high-value early customers fast while learning exact objections firsthand.',
    tactics: [
      'DM prospects on X or LinkedIn with a specific observation before writing your full product.',
      'Offer to build a custom demo or starter page for free to land your first 10 paying customers (Liinks).',
      'Trade 7 extra trial days for a 15-minute Calendly discovery call (Fastlane) and turn wins into LinkedIn posts.',
    ],
    outcomes: '$31.5K MRR (Liinks), $40K MRR (Bazzly), $55K/mo via in-person iPad demos (Avenue), $69K MRR (Fastlane).',
    avoid: 'Blasting untargeted automated templates that burn your domain and earn instant spam reports.',
  },
  {
    key: 'marketplaces',
    label: 'ASO, GitHub & launches',
    shortLabel: 'Launches',
    adoptionPct: 11,
    speed: 'Launch wk to 3 mo',
    monthlyCost: '$0 (GitHub/PH) · $50-$150/mo ASO',
    bestFor: 'Capturing built-in marketplace search intent and compressing launch momentum into one spike.',
    tactics: [
      'Research App Store or Chrome Web Store keywords before naming your product (HabitKit).',
      'For open source, coordinate GitHub README, 60s demo, HN, Reddit, and X into one week to hit Trending.',
      'Use Product Hunt for launch-week proof and AppSumo when you want an early cash injection.',
    ],
    outcomes: '10K GitHub stars in 43 days (AFFiNE), 5M downloads / $17K MRR (Postiz), $70K net in 60 days on AppSumo (Rybbit), $50K/mo ASO (HabitKit).',
    avoid: 'Treating launch day as your entire marketing plan without a compounding follow-up channel.',
  },
];

export const PRICING_TIERS: PricingTier[] = [
  {
    method: 'Reddit, X & DIY SEO',
    monthlyCost: '$0 cash',
    timeOrSetup: '5 to 8 hrs/week',
    whenToUse: 'Stage 1: validate hooks, buyer language, and first 10 to 50 customers.',
    realBenchmark: 'Leeddit ($1.2K MRR in 6 wks), Scratch AI (20K downloads at $0)',
  },
  {
    method: 'Cold outreach or ASO stack',
    monthlyCost: '$0 to $150/mo',
    timeOrSetup: 'Warmup domains or ASO tool + $99/yr Apple',
    whenToUse: 'Direct B2B customer discovery or App Store / marketplace naming.',
    realBenchmark: 'Bazzly ($40K MRR), HabitKit ($50K/mo portfolio)',
  },
  {
    method: 'UGC slideshow VA',
    monthlyCost: '$200 to $500/mo',
    timeOrSetup: '2 to 3 daily posts across accounts',
    whenToUse: 'After you find one organic TikTok/Reels outlier format that consistently gets views.',
    realBenchmark: 'Stacker ($20K -> $50K/mo)',
  },
  {
    method: 'Niche micro-creator retainer',
    monthlyCost: '$500 to $1,500/mo',
    timeOrSetup: 'Or 20% to 50% affiliate rev-share',
    whenToUse: 'Daily authentic short-form clips with collab posts.',
    realBenchmark: 'State Shift ($15K/mo), Wrestle AI ($40K/mo phase)',
  },
  {
    method: 'Freelance SEO writers',
    monthlyCost: '$1,000 to $3,000/mo',
    timeOrSetup: 'After 50 to 60+ daily search clicks',
    whenToUse: 'Scaling high-intent guides once Google Analytics proves search conversion.',
    realBenchmark: 'Angel Match ($20K -> $43K MRR)',
  },
  {
    method: 'Paid ads test floor',
    monthlyCost: '$3,000 to $6,000/mo',
    timeOrSetup: '$100 to $200/day minimum',
    whenToUse: 'Purchase-event Meta, TikTok, or Google Search once funnel converts.',
    realBenchmark: 'Wrestle AI ($117K/28d), Excel Exercises ($30K/mo)',
  },
  {
    method: 'Paid creative scale',
    monthlyCost: '$20,000 to $30,000/mo',
    timeOrSetup: 'Weekly 5 to 10 creative variations',
    whenToUse: 'Only after verified ROAS, payback period, and low churn.',
    realBenchmark: 'GetEbook.ai ($130K in <4 mo), Symmetry ($160K/mo)',
  },
];

export const ALGORITHM_SIGNALS: AlgorithmSignal[] = [
  {signal: 'Share via copy link', weight: 20.0, direction: 'positive', note: 'Largest standalone weight (28x a like). Make visuals people paste into Slack or Discord.'},
  {signal: 'Reply to mutual follow', weight: 20.0, direction: 'positive', note: '+5.0 base reply plus +15.0 mutual-follow boost on original posts.'},
  {signal: 'Reply, quote, or DM share', weight: 5.0, direction: 'positive', note: 'High-intent conversation and direct sharing signals.'},
  {signal: 'Follow author', weight: 4.0, direction: 'positive', note: 'Signals profile value beyond a single post.'},
  {signal: 'General share', weight: 2.12, direction: 'positive', note: 'Standard share-sheet interaction.'},
  {signal: 'Repost', weight: 1.0, direction: 'positive', note: 'Baseline amplification.'},
  {signal: 'Like', weight: 0.71, direction: 'positive', note: 'Low relative weight compared to shares and mutual replies.'},
  {signal: 'Click dwell time', weight: 0.385, direction: 'positive', note: 'Continuous multiplier for readers who expand and read.'},
  {signal: 'Block author', weight: -31.2, direction: 'negative', note: 'Triggered by aggressive outreach or reply spam.'},
  {signal: 'Not interested', weight: -55.7, direction: 'negative', note: 'Silent penalty from generic hype or off-topic bait.'},
  {signal: 'Mute author', weight: -58.8, direction: 'negative', note: 'Triggered by repetitive launch spam.'},
  {signal: 'Report', weight: -234.0, direction: 'negative', note: 'Severe negative weight applied to predicted report probability.'},
];

export const AI_MARKETING_OS_LAYERS: MarketingOsLayer[] = [
  {
    layer: 'Layer 1',
    name: '7-file business context',
    source: 'Adapted from @daki3crypto',
    role: 'Portable Markdown files so your agent never starts from a blank chat.',
    items: [
      'product.md, customers.md, positioning.md, and market.md',
      'brand.md (voice and examples liked/rejected) + metrics.md (CAC, LTV, retention)',
      'experiments.md + decisions.md recording why campaigns were approved or killed',
    ],
  },
  {
    layer: 'Layer 2',
    name: 'Empirical decision layer',
    source: 'This repo: SKILL.md + data/',
    role: 'Grounds strategy, pricing, outlier math, and X post scoring in verified benchmarks.',
    items: [
      'Audits conversion leaks before paid spend and picks a 2-channel stack for your budget',
      'Applies outlier multiple math (100/0 -> 80/20) and The Capture Bridge',
      'Scores X drafts against live xai-org/x-algorithm weights and 1,209-post format data',
    ],
  },
  {
    layer: 'Layer 3',
    name: '53 specialist execution skills',
    source: 'github.com/coreyhaines31/marketingskills',
    role: 'MIT-licensed specialist modules installed with one command once strategy is set.',
    items: [
      'CRO & retention: cro, signup, onboarding, paywalls, churn-prevention',
      'Search & copy: seo-audit, ai-seo, programmatic-seo, aso, copywriting, cold-email, emails',
      'Paid & launch: ads, ad-creative, analytics, free-tools, launch, pricing, competitors',
    ],
  },
];

export const X_ARTICLES: XArticleItem[] = [
  {
    id: 'flagship-masterclass',
    badge: 'Flagship masterclass',
    title: 'How to market anything in 2026: every platform, real prices, proven tactics, and the AI marketing OS',
    subtitle: 'Why most launches stall in week one, what actually works across all 9 platforms, real monthly budgets from $0 to $30K, the outlier math behind viral formats, and an open-source skill + dataset paired with Corey Haines 53 marketingskills.',
    coverChart: 'charts/01-platform-adoption.png',
    readTime: '11 min read',
    promoTweet: `You spend two weeks shipping something useful, post the launch link, and watch it stall at 140 views.

Most founders quit there because every thread contradicts the last one.

I pulled together all 9 marketing platforms, real 2026 prices ($0 to $30K/mo), outlier format math, live X algorithm weights, 16 clean diagrams, and a 3-layer AI marketing OS pairing our open-source SKILL.md + dataset with @coreyhaines31's 53 marketingskills (researched with @getcontextdev):

[Link to X Article 1]`,
    body: `You spend two weeks building something useful.

You polish the landing page, record a quick video, hit post on X, and refresh the tab for three hours. The post stalls at 140 views and two pity likes from friends.

So you start scrolling marketing threads to figure out what went wrong. One guy swears paid ads are dead. The next says organic content is a waste of time. A third tells you to post five hot takes a day until the feed notices you. You bounce between Reddit, TikTok, and cold email for ten days each. Maybe you burn a few hundred dollars on boosted posts that bring zero signups. By week six, you start wondering if your product is the problem.

Half the builders I know quit right in that valley. They did not fail because the code was bad. They failed because they picked tactics in the wrong order, spent money before fixing screen one of onboarding, and never turned rented views into an audience they own.

I pulled together real founder playbooks, live platform ranking code, and working practitioner systems using Context (@getcontextdev) to map what actually works right now. Once you see the structure underneath, marketing stops feeling like a slot machine.

Every major platform works when you match it to the right tactic, conversion fix, and monthly budget.

## 1. Access: you do not have a channel problem

Claim. Most founders think they picked the wrong platform. Almost always, they picked the wrong way into that platform.

Explanation. As J.B. (@VibeMarketer_) lays out, there are only four ways into any channel: Build (owned, $0 cash, slow), Partner (fastest from zero, borrow trust from 5 to 10 niche creators or apps), Pay (instant signal, stops when budget stops), or Acquire (owned day one, costs capital). The worst box is slow and rented: posting for months without moving followers onto an email list or product account.

[Insert charts/13-four-ways-to-access.png]

Examples. Run The Partner Test before paying a creator: if you stopped emailing them tomorrow, would they still mention your product? Yes means you built a partner via rev-share, product fit, or integration. No means you rented one post.

Do this today. Write your #1 customer at the top of a page, list one option under Build, Partner, Pay, and Acquire, and circle one fast option plus one owned option for the next 30 days.

## 2. Every major platform works when you match the tactic and budget

Claim. Anyone telling you an entire platform is dead is usually selling a course on another one.

Explanation. Nearly four in five growing startups (77%) run two or three channels at once, pairing one fast-feedback lever with one compounding engine.

[Insert charts/01-platform-adoption.png]
[Insert charts/02-all-platforms.png]

Examples across all 9 platforms:
- Reddit & niche communities (44.7%, $0): keyword alerts, recruit early testers, honest teardowns. Levla ($20K/mo), Leeddit ($1.2K MRR in 6 wks), App Alchemy ($17K/mo).
- X & build in public (34.1%, $0): diagrams (4.87x), 25-45s zoomed demos (2.62x), save-lists (1.66x), 10 daily mutual replies (+20.0). VGola, State Shift, Buildpad #4 PH.
- Short-form video (30.3%, $0 DIY to $1.5K/mo): 2-3 daily clips adapting proven hooks -> slideshow VA ($200-$500/mo) or micro-creators. Scratch AI (20K downloads in 30d at $0), Stacker ($50K/mo), Symmetry ($160K/mo).
- Paid ads (27.3%, $3K-$6K/mo test floor): purchase-event optimization only, graduate organic winners, ASA Search Match OFF on exact competitor names. Picmim (2x MRR in 30d), Excel Exercises ($30K/mo), Wrestle AI ($117K/28d), GetEbook.ai ($130K in <4 mo).
- SEO & free tools (27.3%, $0 DIY to $3K/mo writers): zero-signup utility on exact search URLs plus daily guides from Search Console & Reddit questions. Soundboost (3K -> 30K signups/mo, $38K MRR), Pep IQ (590K clicks/yr, $14K MRR), Vaultaire ($41K/mo).
- YouTube (23.5%, $0-$300/mo), Creators (22.7%, 20-50% rev-share), LinkedIn & outreach (17.4%/13.6%, $0-$150/mo), ASO/GitHub/launches (11.4%/10.6%/3.8%, $0-$150/mo).

[Insert charts/03-marketing-pricing.png]
[Insert charts/04-speed-vs-compounding.png]
[Insert charts/06-two-channel-stacks.png]
[Insert charts/05-achievable-outcomes.png]

## 3. Attention: stop inventing hooks from a blank doc

Claim. Guessing what will go viral from a blank page is the slowest way to grow on social media.

Explanation. Raw views hide the creator's existing audience. As Jake Coppen (@jakecoppen) teaches, judge every post by its outlier multiple. Start from zero with a 100/0 split (100% proven 5x+ skeletons, 0% invented from scratch), then shift to 80/20 once your own posts give you data.

[Insert charts/14-outlier-multiple-split.png]

Examples. Big account averaging 1M views hits 900K -> 0.9x (skip it). Small account averaging 1K views hits 100K -> 100x (copy the skeleton). Plug organic winners straight into your short-form-to-paid or Reddit-to-SEO loop:

[Insert charts/09-shortform-paid-engine.png]
[Insert charts/10-seo-community-flywheel.png]

## 4. X mechanics: write for shares and mutual replies, not likes

Claim. Chasing likes on X keeps reach flat. Copy-link shares and mutual conversations move the timeline.

Explanation. Live weights from github.com/xai-org/x-algorithm put copy-link shares (+20.0) and mutual-follow replies (+20.0) at 28x the weight of a like (+0.71). Engagement pods carry 0 weight in scoring.rs. Accounts under 50K followers get a Cold Start lift to ~Slot 15 while under 200 views and under 2 hours old (@ryangrowthh). Run a 60/30/10 TOF/MOF/BOF mix.

[Insert charts/07-x-algorithm-weights.png]

Examples. Across 1,209 build-in-public posts: system maps (4.87x), launch demos (2.62x), real-artifact reply-gates (2.03x), save-lists (1.66x, 1.84% bookmarks). Avoid bare questions (0.80x), quote-tweet commentary (-25%), and bare leading-number openers (0% of 10x outliers). Thursday holds 25.6% of 10x outliers.

[Insert charts/08-x-post-formats.png]

## 5. Trust, conversion leaks, and The Capture Bridge

Claim. Doubling trial conversion cuts acquisition cost in half on every platform, yet most founders keep buying traffic for a leaky funnel.

Explanation. Strangers need a sharp hook. Warm buyers need raw proof like customer DM screenshots instead of glossy 5-star cards (@VibeMarketer_). Point your bio, pinned post, and reply CTAs through The Capture Bridge (one free tool, checklist, or dataset) into an owned email list or product account. Ask "What are you working on right now?" in the welcome email.

[Insert charts/11-conversion-multipliers.png]
[Insert charts/15-capture-bridge-and-proof.png]

Examples. Soundboost removed its signup wall before first value (3K -> 30K monthly signups, $38K MRR). PrayerLock built a 3-screen aha moment (3% -> 15% trial conversion). Bazzly cut churn before paid ads ($800 -> $1,500 LTV, $40K MRR). Fastlane traded 7 extra trial days for 15-minute calls ($69K MRR).

## 6. The 3-layer AI marketing operating system

Claim. Opening a blank AI chat and asking for a marketing plan produces generic fluff because the model knows nothing about your buyers or real numbers.

Explanation. Top solo marketers work like engineers (@daki3crypto), wiring three layers into Claude Code, Cursor, Codex, or Factory Droid:
- Layer 1: 7 context files (product.md, customers.md, positioning.md, market.md, brand.md, metrics.md, experiments.md + decisions.md).
- Layer 2: Our open-source SKILL.md + data/ JSON benchmarks (researched with @getcontextdev).
- Layer 3: Corey Haines' 53 specialist skills via npx skills add coreyhaines31/marketingskills (cro, copywriting, seo-audit, ai-seo, aso, ads, cold-email, free-tools, onboarding, pricing, analytics).

[Insert charts/16-ai-marketing-os.png]
[Insert charts/12-skill-dataset-workflow.png]

Examples. Every Friday, review real CAC, LTV, and activation in 20 minutes and log what worked back into metrics.md and experiments.md so Monday's agent starts smarter than last week's.`,
  },
  {
    id: 'x-algorithm-mechanics',
    badge: 'X deep dive',
    title: 'Winning the X Timeline in 2026-2027: Algorithm Weights, Cold Start Boost, and Formats That Actually Travel',
    subtitle: 'Live weights from xai-org/x-algorithm paired with 1,209 build-in-public posts, the <50K Cold Start lift, and the 60/30/10 content funnel.',
    coverChart: 'charts/07-x-algorithm-weights.png',
    readTime: '5 min read',
    promoTweet: `Copy-link shares (+20.0) and mutual-follow replies (+20.0) outweigh likes (+0.71) by 28x in X's open-source code, and accounts under 50K followers get a 2-hour Cold Start lift to ~Slot 15.

Full breakdown of the live weights, 1,209-post format multiples, and Capture Bridge (with @getcontextdev):

[Link to X Article 2]`,
    body: `# Winning the X Timeline in 2026-2027: Algorithm Weights, Cold Start Boost, and Formats That Actually Travel

You do not need to guess what X rewards. The ranking weights live in public at github.com/xai-org/x-algorithm.

When you pair that code with 1,209 build-in-public posts (analyzed with @getcontextdev) and practitioner systems from @ryangrowthh, four rules explain almost all organic reach on X.

[Insert charts/07-x-algorithm-weights.png]

1. Copy-link shares (+20.0) and mutual replies (+20.0) dominate likes (+0.71) by 28x. Direct navigation from engagement pods carries 0 weight in scoring.rs.
2. Small accounts (<50K followers, <200 impressions, <2 hours old) get a Cold Start lift toward Slot 15 in viewers' For You feeds. Stay active in the replies during those first 2 hours.
3. Format choice drives outlier reach: System maps (4.87x), launch posts + 25-45s zoomed demo (2.62x), real-artifact reply-gates (2.03x), save-lists (1.66x, 1.84% bookmark rate). Avoid standalone questions (0.80x), quote-tweet commentary (-25%), and bare leading-number openers (0% of 10x outliers).

[Insert charts/08-x-post-formats.png]

4. Bridge X attention into an owned list: run 60-70% TOF (reach), ~30% MOF (proof & X Articles), and ~10% BOF (offers), pointing your bio, pinned post, and reply CTAs to one free tool or dataset that captures emails.

[Insert charts/15-capture-bridge-and-proof.png]`,
  },
  {
    id: 'ai-marketing-os-budget',
    badge: 'AI Marketing OS',
    title: 'Build a Solo AI Marketing Operating System: $0 to $30K/Month Cost Ladder + 53 Open-Source Skills',
    subtitle: 'Stop prompting AI from a blank chat. Wire a 7-file context layer, real founder pricing & conversion benchmarks, and coreyhaines31/marketingskills into one weekly loop.',
    coverChart: 'charts/16-ai-marketing-os.png',
    readTime: '6 min read',
    promoTweet: `Asking a blank AI chat to "write a marketing plan" gives you generic slop.

Instead, wire 3 layers into Claude Code / Cursor / Codex:
1. 7-file business context (product.md -> experiments.md)
2. Our empirical SKILL.md + founder dataset (all 9 channels, real $0-$30K costs, X weights)
3. @coreyhaines31's 53 specialist marketingskills (npx skills add coreyhaines31/marketingskills)

Full setup guide + cost ladder (researched with @getcontextdev):

[Link to X Article 3]`,
    body: `# Build a Solo AI Marketing Operating System: $0 to $30K/Month Cost Ladder + 53 Open-Source Skills

Most founders waste money in two places: buying ads before fixing onboarding, and asking AI for marketing plans without giving it real context or market data.

[Insert charts/03-marketing-pricing.png]

## Step 1: Match your spend to your stage
- $0/mo: Reddit, X, DIY TikTok/Reels, cold DMs, and zero-signup free SEO tools.
- $200 to $1,500/mo: Slideshow VA ($200-$500/mo) or 1-3 niche micro-creators ($500-$1.5K/mo or 20-50% rev-share) once an organic hook breaks out.
- $3,000 to $6,000/mo ($100-$200/day): Purchase-optimized Meta, TikTok, Google, or Apple Search Ads backing proven winners.
- $20,000 to $30,000/mo: Weekly creative refresh scale only after ROAS and churn are proven.

## Step 2: Fix activation before buying more clicks

[Insert charts/11-conversion-multipliers.png]

Doubling trial conversion cuts effective CAC in half on every platform: let users experience value before signup (Soundboost 3K -> 30K/mo), deliver a 3-screen aha moment (PrayerLock 3% -> 15%), and trade 7 extra trial days for 15-minute customer calls (Fastlane $69K MRR).

## Step 3: Wire the 3-layer AI Marketing Operating System

[Insert charts/16-ai-marketing-os.png]

1. Create your 7 business context files (product.md, customers.md, positioning.md, market.md, brand.md, metrics.md, experiments.md + decisions.md).
2. Drop our open-source SKILL.md + data/ (researched with @getcontextdev) into your repo for empirical channel selection, real pricing bands, outlier math, and X algorithm scoring.
3. Run npx skills add coreyhaines31/marketingskills to add Corey Haines' 53 specialist execution skills (cro, copywriting, seo-audit, ai-seo, ads, cold-email, free-tools, onboarding, analytics).

Review CAC, LTV, and activation every Friday and write what worked back into experiments.md.`,
  },
];

export const LAUNCH_POSTS: LaunchPost[] = [
  {
    title: 'Post 1: Flagship launch + 16-chart playbook',
    attach: 'charts/01-platform-adoption.png + charts/16-ai-marketing-os.png',
    body: `Shipping code is cheap. Getting strangers to notice, trust, and pay for it is the only moat left.

Every major platform works when matched to the right tactic and budget:
- Reddit & communities (45%): answer buyer threads & recruit testers ($0)
- X in public (34%): diagrams (4.87x), 30s demos & mutual replies ($0)
- Short-form video (30%): copy 5x+ small-account outlier skeletons ($0-$1.5K/mo)
- Paid ads (27%): purchase-event scale after organic proof ($100-$200/day floor)
- SEO & free tools (27%): zero-signup utilities + daily guides ($0-$3K/mo)

I built a 16-chart playbook + open-source SKILL.md & dataset that pairs directly with @coreyhaines31's 53 marketingskills inside Claude Code / Cursor / Codex (researched with @getcontextdev).

Full article & repo below.`,
  },
  {
    title: 'Post 2: The only 4 ways into any channel',
    attach: 'charts/13-four-ways-to-access.png',
    body: `There are dozens of marketing channels, but only 4 ways into any of them:
- Build: slow, $0 cash, owned forever
- Partner: fastest from zero (go deep with 5-10 niche creators or apps)
- Pay: instant signal, stops when budget stops
- Acquire: owned day one, requires capital

The trap most founders fall into: Slow AND Rented. Posting daily for months without moving followers onto an email list or product account.

Run The Partner Test before paying a creator: if you stopped emailing them tomorrow, would they still mention you?`,
  },
  {
    title: 'Post 3: Outlier multiple rule (0.9x vs. 100x)',
    attach: 'charts/14-outlier-multiple-split.png',
    body: `Stop copying big accounts by raw view count. Raw views lie.

- Big account averaging 1M views gets 900K on a post -> 0.9x (skip it, their audience carried it)
- Small account averaging 1K views gets 100K on a post -> 100x (copy the skeleton, the format did all the work)

Starting from zero: run 100% proven outlier structures, 0% invented from a blank doc. Once your posts give you data, shift to 80% proven / 20% original bets.

Copy the pacing and hook rhythm, never steal footage or words.`,
  },
  {
    title: 'Post 4: Real 2026 marketing prices',
    attach: 'charts/03-marketing-pricing.png',
    body: `Most founders burn marketing cash because they spend at the wrong stage.

Real monthly cost bands in 2026:
- Reddit, X, DIY TikTok & SEO: $0 cash (5-8 hrs/wk)
- Cold outreach or ASO tools: $0 - $150/mo
- Slideshow VA for proven hooks: $200 - $500/mo
- Niche micro-creator retainer: $500 - $1,500/mo (or 20-50% rev-share)
- Freelance SEO writers: $1K - $3K/mo (after 60+ daily clicks)
- Paid ads test floor: $3K - $6K/mo ($100-$200/day minimum)

Prove the hook and fix onboarding at $0 before buying clicks.`,
  },
  {
    title: 'Post 5: X algorithm weights & Cold Start boost',
    attach: 'charts/07-x-algorithm-weights.png + charts/15-capture-bridge-and-proof.png',
    body: `Three things inside X's live open-source code (xai-org/x-algorithm) change how you post:

- Copy-link shares (+20.0) and mutual-follow replies (+20.0) outweigh likes (+0.71) by 28x
- Small accounts (<50K followers, <200 views, <2 hrs old) get a Cold Start lift to ~Slot 15 in For You
- Engagement pods via direct links carry 0 ranking weight in scoring.rs

Make visuals people paste into Slack, win your first 2 hours in the replies, and point your bio + pinned post to one free resource that captures an email.`,
  },
  {
    title: 'Post 6: The 3-layer AI Marketing OS',
    attach: 'charts/16-ai-marketing-os.png',
    body: `Asking a blank AI chat to "write a marketing plan" gives you generic slop.

Wire 3 layers into Claude Code, Cursor, or Codex instead:
1. 7-file business context (product.md, customers.md, positioning.md, market.md, brand.md, metrics.md, experiments.md)
2. Our open-source SKILL.md + founder dataset (all 9 platforms, real $0-$30K costs, X algorithm weights)
3. @coreyhaines31's 53 specialist marketingskills (npx skills add coreyhaines31/marketingskills)

Researched with @getcontextdev. Zero CLI bloat, drop the files in and ship.`,
  },
];

export const AGENT_SKILL_TEXT = `---
name: founder-marketing-playbook
description: "Empirical marketing decision layer for AI coding agents. Audits product context and conversion leaks, picks a 2-channel stack across all 9 platforms with real 2026 cost bands ($0 to $30K/mo), applies outlier multiple math (100/0 -> 80/20) and The Capture Bridge, scores X drafts against live xai-org/x-algorithm weights, and routes deep execution to coreyhaines31/marketingskills."
---

# Founder Marketing Playbook Skill

Layer 1 — Business context (7 files + decisions.md):
Inspect or create product.md, customers.md, positioning.md, market.md, brand.md, metrics.md, experiments.md, and decisions.md.

Layer 2 — Conversion audit, access path & 2-channel stack:
1. Flag top 2 conversion & raw-proof fixes before any paid spend (zero-signup value, 3-screen aha moment, discovery call CTA).
2. Choose 1 of 4 access paths (Build, Partner, Pay, Acquire) and avoid Slow + Rented. Run The Partner Test before creator deals.
3. Pair 1 fast-feedback lever (Reddit, X, Short-form video, Cold DM, or Paid ads) with 1 compounding engine (SEO/free tool, YouTube, ASO, or GitHub) matched to real monthly budget ($0, $200-$1.5K, $3K-$6K, or $20K+).
4. Wire The Capture Bridge (Rented -> Free Resource -> Owned email or product account).

Layer 3 — Outlier math & live X scoring:
- Apply Outlier Multiple math (0.9x skip vs. 100x copy) with a 100/0 -> 80/20 content split.
- Score every X draft against xai-org/x-algorithm (+20 copy-link share, +20 mutual reply, <50K 2-hr Cold Start boost, +0.385 dwell; avoid bare-number openers, bare questions 0.80x, and engagement pods).

Layer 4 — Specialist execution (53 skills):
Install npx skills add coreyhaines31/marketingskills and route deep work to cro, copywriting, seo-audit, ai-seo, aso, ads, cold-email, free-tools, onboarding, pricing, and analytics.`;
