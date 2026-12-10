import {useEffect, useMemo, useState} from 'react';
import {
  AGENT_SKILL_TEXT,
  AI_MARKETING_OS_LAYERS,
  ALGORITHM_SIGNALS,
  CHART_ASSETS,
  LAUNCH_POSTS,
  MARKETINGSKILLS_INSTALL_CMD,
  PLATFORM_PLAYBOOKS,
  PRICING_TIERS,
  X_ARTICLES,
  type PlatformKey,
} from '@/data/playbookData';
import {cn} from '@/lib/lime/utils';
import {Badge} from '@/components/lime/ui/badge';
import {Button} from '@/components/lime/ui/button';
import {Card, CardContent, CardDescription, CardHeader, CardTitle} from '@/components/lime/ui/card';
import {CopyButton} from '@/components/lime/ui/copy-button';
import {Field, FieldDescription, FieldLabel} from '@/components/lime/ui/field';
import {List, ListItem} from '@/components/lime/ui/list';
import {Progress} from '@/components/lime/ui/progress';
import {Segmented, SegmentedItem} from '@/components/lime/ui/segmented';
import {Separator} from '@/components/lime/ui/separator';
import {
  Sheet,
  SheetBody,
  SheetClose,
  SheetContent,
  SheetDescription,
  SheetFooter,
  SheetHeader,
  SheetTitle,
} from '@/components/lime/ui/sheet';
import {Table, TableBody, TableCell, TableHead, TableHeader, TableRow} from '@/components/lime/ui/table';
import {Tabs, TabsContent, TabsList, TabsTrigger} from '@/components/lime/ui/tabs';
import {Textarea} from '@/components/lime/ui/textarea';
import {Insight} from '@/components/lime/ai/insight';

type PostFormat = 'system-map' | 'launch' | 'save-list' | 'build-log';
type ChartFilter = 'All' | 'Platforms' | 'Pricing & outcomes' | 'X mechanics' | 'Playbooks & skill';

interface AuditCheck {
  title: string;
  detail: string;
  status: 'pass' | 'warn' | 'fail';
}

const FORMAT_MULTIPLIERS: Record<PostFormat, {label: string; multiple: string; points: number}> = {
  'system-map': {label: 'System map / diagram', multiple: '4.87x', points: 32},
  launch: {label: 'Launch + short demo', multiple: '2.62x', points: 24},
  'save-list': {label: 'Save-list / folder tree', multiple: '1.66x', points: 20},
  'build-log': {label: 'Milestone log', multiple: '1.15x', points: 14},
};

function auditDraftPost(draft: string, format: PostFormat): {score: number; checks: AuditCheck[]; targetSignal: string} {
  const trimmed = draft.trim();
  const len = trimmed.length;
  const firstLine = trimmed.split('\n')[0] ?? '';
  const checks: AuditCheck[] = [];

  let score = FORMAT_MULTIPLIERS[format].points;

  if (len === 0) {
    return {
      score: 0,
      targetSignal: 'Paste a draft post to score it',
      checks: [
        {
          title: 'Waiting for draft text',
          detail: 'Add your opening line and body to check length, hook, and live X algorithm signals.',
          status: 'warn',
        },
      ],
    };
  }

  if (len >= 140 && len <= 280) {
    score += 22;
    checks.push({
      title: 'Peak engagement length',
      detail: `${len} characters sits inside the 140 to 280 range (1.54% median engagement rate).`,
      status: 'pass',
    });
  } else if (len > 280) {
    score += 24;
    checks.push({
      title: 'Outlier reach length',
      detail: `${len} characters qualifies for +36% median outlier reach and click dwell (+0.385).`,
      status: 'pass',
    });
  } else {
    score += 10;
    checks.push({
      title: 'Short post length',
      detail: `${len} characters is under 140. Expand with 2 to 4 concrete lines to lift dwell.`,
      status: 'warn',
    });
  }

  if (/^\d/.test(firstLine)) {
    score -= 14;
    checks.push({
      title: 'Starts with a bare number',
      detail: '0% of 10x build-in-public outliers open with a bare leading number. Lead with the takeaway instead.',
      status: 'fail',
    });
  } else {
    score += 12;
    checks.push({
      title: 'Clean opening character',
      detail: 'Does not open with a bare number.',
      status: 'pass',
    });
  }

  if (/^[a-z]/.test(firstLine)) {
    score -= 8;
    checks.push({
      title: 'Lowercase opening line',
      detail: 'All-lowercase openers appear in 12% of outliers vs. 27% of average posts. Capitalize the first word.',
      status: 'warn',
    });
  } else {
    score += 8;
    checks.push({
      title: 'Sentence-case opening',
      detail: 'Crisp capitalized first line reads cleanly in Home Timeline.',
      status: 'pass',
    });
  }

  const hasConcreteMetric = /(\$|\d+%|\d+x|\d+\s?(ms|s|k|m|arr|mrr|stars))/i.test(trimmed);
  if (hasConcreteMetric) {
    score += 14;
    checks.push({
      title: 'Concrete metric detected',
      detail: 'Specific dollar, percentage, or scale figures lift outlier odds (26% vs. 21%).',
      status: 'pass',
    });
  } else {
    checks.push({
      title: 'No concrete metric found',
      detail: 'Add one real number (cost, MRR, signups, conversion delta, or latency).',
      status: 'warn',
    });
  }

  if (trimmed.includes(':') && trimmed.includes('\n')) {
    score += 10;
    checks.push({
      title: 'Scannable structured breakdown',
      detail: 'Colon-led lists and trees earn bookmarks (1.84%) and click dwell.',
      status: 'pass',
    });
  }

  if (/\?$/.test(trimmed) && len < 140) {
    score -= 18;
    checks.push({
      title: 'Bare question risk',
      detail: 'Standalone question tweets underperform median reach at 0.80x. Pair any question with proof first.',
      status: 'fail',
    });
  }

  if (/https?:\/\//i.test(trimmed)) {
    score -= 8;
    checks.push({
      title: 'External URL inside main post',
      detail: 'Keep the chart or insight native for dwell (+0.385) and drop links in the first reply.',
      status: 'warn',
    });
  }

  const clamped = Math.max(5, Math.min(100, score));
  const targetSignal =
    format === 'system-map'
      ? 'Share via copy link (+20.0)'
      : format === 'save-list'
        ? 'Bookmarks and click dwell (+0.385)'
        : format === 'launch'
          ? 'Copy-link share (+20.0) and follow (+4.0)'
          : 'Mutual reply (+20.0)';

  return {score: clamped, checks, targetSignal};
}

export default function App() {
  const [scrolled, setScrolled] = useState(false);
  const [dark, setDark] = useState(false);
  const [skillOpen, setSkillOpen] = useState(false);
  const [activeTab, setActiveTab] = useState('playbook');
  const [platformKey, setPlatformKey] = useState<PlatformKey>('reddit');
  const [chartFilter, setChartFilter] = useState<ChartFilter>('All');
  const [draftFormat, setDraftFormat] = useState<PostFormat>('system-map');
  const [draftText, setDraftText] = useState(
    `Every major marketing channel works when matched to the right tactic and budget.\n\nReal 2026 cost ladder across growing startups:\n- Reddit, X & DIY SEO: $0 cash (5-8 hrs/wk)\n- Slideshow VA for proven hooks: $200-$500/mo\n- Niche micro-creator retainer: $500-$1,500/mo\n- Purchase-event paid ads test floor: $100-$200/day\n\nFull 16-chart playbook + open-source AI Marketing OS attached below.`,
  );

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 8);
    window.addEventListener('scroll', onScroll, {passive: true});
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  useEffect(() => {
    if (dark) {
      document.documentElement.setAttribute('data-theme', 'dark');
    } else {
      document.documentElement.removeAttribute('data-theme');
    }
  }, [dark]);

  const activePlatform = useMemo(
    () => PLATFORM_PLAYBOOKS.find(item => item.key === platformKey) ?? PLATFORM_PLAYBOOKS[0],
    [platformKey],
  );

  const visibleCharts = useMemo(
    () =>
      chartFilter === 'All'
        ? CHART_ASSETS
        : CHART_ASSETS.filter(item => item.category === chartFilter),
    [chartFilter],
  );

  const audit = useMemo(() => auditDraftPost(draftText, draftFormat), [draftText, draftFormat]);

  return (
    <div className="min-h-dvh bg-page text-fg">
      <header
        className={cn(
          'sticky top-0 z-10 flex h-14 items-center bg-page transition-[border-color] duration-(--dur-fast)',
          scrolled && 'border-b border-line',
        )}
      >
        <div className="mx-auto flex w-full max-w-5xl items-center justify-between gap-2 px-4 sm:px-6">
          <h1 className="truncate text-base leading-tight font-semibold tracking-tight sm:text-xl">
            Founder marketing playbook
          </h1>
          <div className="flex shrink-0 items-center gap-1.5 sm:gap-2">
            <Button variant="ghost" size="sm" onClick={() => setDark(prev => !prev)}>
              {dark ? 'Light' : 'Dark'}
            </Button>
            <Button size="sm" onClick={() => setSkillOpen(true)}>
              Skill &amp; dataset
            </Button>
          </div>
        </div>
      </header>

      <main className="mx-auto flex w-full max-w-5xl min-w-0 flex-col gap-8 px-4 pt-6 pb-16 sm:px-6 sm:pt-10">
        <section className="flex flex-col gap-4">
          <h2 className="text-2xl leading-tight font-semibold tracking-tight sm:text-3xl">
            Every platform works when matched to the right tactic and budget.
          </h2>
          <p className="max-w-prose text-base leading-normal text-fg-2">
            A complete guide to marketing in 2026 and 2027: the 4 ways into any channel, what works
            across all 9 platforms, real monthly costs from $0 to $30K, outlier format math, The
            Capture Bridge, 16 embedded Geist SVGs, and a 3-layer AI Marketing OS pairing our skill
            and dataset with Corey Haines&apos; 53 specialist marketingskills.
          </p>
          <div className="flex flex-wrap items-center gap-3 text-sm text-fg-3">
            <span>By @bydhruvil</span>
            <span>December 2026</span>
            <span>Researched with Context (@getcontextdev)</span>
          </div>
        </section>

        <Tabs value={activeTab} onValueChange={value => setActiveTab(String(value))}>
          <TabsList className="max-w-full overflow-x-auto">
            <TabsTrigger value="playbook">Playbook</TabsTrigger>
            <TabsTrigger value="charts">16 SVGs</TabsTrigger>
            <TabsTrigger value="articles">X articles</TabsTrigger>
            <TabsTrigger value="scorer">X scorer</TabsTrigger>
            <TabsTrigger value="posts">X posts</TabsTrigger>
          </TabsList>

          {/* TAB 1: COMPLETE PLAYBOOK */}
          <TabsContent value="playbook" className="flex flex-col gap-10 pt-6">
            <section className="flex flex-col gap-4">
              <h2 className="text-lg font-semibold">Access: the only 4 ways into any channel</h2>
              <p className="max-w-prose text-sm leading-normal text-fg-2">
                Every marketing channel falls into Build, Partner, Pay, or Acquire. Avoid the
                slow-and-rented trap of posting daily for months without moving followers onto an
                email list or product account, and run The Partner Test before paying a creator:
                would they still mention you if you stopped emailing them tomorrow?
              </p>

              <div className="grid gap-6 sm:grid-cols-2">
                <Insight
                  title="Startups running 2+ channels"
                  figure="77%"
                  basis="averaging 3.0 channels"
                  points={[36, 44, 53, 62, 70, 77]}
                />
                <Insight
                  title="Real 2026 marketing cost ladder"
                  figure="$0 - $30K"
                  basis="per month across 7 budget bands"
                  points={[10, 18, 28, 42, 65, 95]}
                  action="Browse 16 SVGs"
                  onAction={() => setActiveTab('charts')}
                />
              </div>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/13-four-ways-to-access.svg"
                  alt="There are only 4 ways into any distribution channel: Build, Partner, Pay, or Acquire"
                  className="block w-full"
                />
              </figure>
            </section>

            <Separator />

            <section className="flex flex-col gap-4">
              <h2 className="text-lg font-semibold">Where founders get customers across all 9 platforms</h2>
              <p className="max-w-prose text-sm leading-normal text-fg-2">
                Nearly four in five growing startups combine one fast-feedback channel with one
                compounding engine. Pick any platform below to inspect its exact tactics, realistic
                monthly cost, time to first customer, and documented founder outcomes.
              </p>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/01-platform-adoption.svg"
                  alt="Where founders actually get customers: 77% multi-channel stack, 45% Reddit and communities, 34% X, plus all other channels"
                  className="block w-full"
                />
              </figure>

              <Segmented
                value={platformKey}
                onValueChange={value => setPlatformKey(value as PlatformKey)}
                className="overflow-x-auto"
              >
                {PLATFORM_PLAYBOOKS.map(item => (
                  <SegmentedItem key={item.key} value={item.key}>
                    {item.shortLabel}
                  </SegmentedItem>
                ))}
              </Segmented>

              <Card variant="surface">
                <CardHeader>
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <CardTitle>{activePlatform.label}</CardTitle>
                    <div className="flex flex-wrap items-center gap-2">
                      <Badge variant="accent">{activePlatform.monthlyCost}</Badge>
                      <Badge variant="neutral">First customer: {activePlatform.speed}</Badge>
                    </div>
                  </div>
                  <CardDescription>{activePlatform.bestFor}</CardDescription>
                </CardHeader>
                <CardContent className="flex flex-col gap-4">
                  <Progress
                    value={activePlatform.adoptionPct}
                    label="Share of growing startups using this channel"
                    valueText={`${activePlatform.adoptionPct}%`}
                  />

                  <div className="flex flex-col gap-1.5">
                    <p className="text-xs font-medium text-fg-3">
                      Winning tactics and methods
                    </p>
                    <List>
                      {activePlatform.tactics.map(tactic => (
                        <ListItem key={tactic} title={tactic} />
                      ))}
                    </List>
                  </div>

                  <div className="flex flex-col gap-1">
                    <p className="text-xs font-medium text-fg-3">
                      What you can achieve
                    </p>
                    <p className="text-sm text-fg">{activePlatform.outcomes}</p>
                  </div>

                  <p className="text-sm text-fg-3">
                    <span className="font-medium text-fg">Watch out for: </span>
                    {activePlatform.avoid}
                  </p>
                </CardContent>
              </Card>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/02-all-platforms.svg"
                  alt="All 9 major platforms ranked by adoption with core winning tactics"
                  className="block w-full"
                />
              </figure>
            </section>

            <Separator />

            <section className="flex flex-col gap-4">
              <h2 className="text-lg font-semibold">Real prices, timelines, and documented outcomes</h2>
              <p className="max-w-prose text-sm leading-normal text-fg-2">
                Match your spending to your stage. Start at $0 to prove hooks and onboarding, hire
                focused leverage ($200 to $1,500/mo) once a format works, and turn on paid ads only
                when you have a $100 to $200/day test budget and a funnel that converts.
              </p>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/03-marketing-pricing.svg"
                  alt="What marketing actually costs in 2026 from $0 cash to $30K per month"
                  className="block w-full"
                />
              </figure>

              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Method</TableHead>
                    <TableHead>Monthly cost</TableHead>
                    <TableHead>When to use it</TableHead>
                    <TableHead>Real benchmark</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {PRICING_TIERS.map(tier => (
                    <TableRow key={tier.method}>
                      <TableCell className="font-medium">{tier.method}</TableCell>
                      <TableCell className="font-mono text-xs">{tier.monthlyCost}</TableCell>
                      <TableCell className="text-fg-2">{tier.whenToUse}</TableCell>
                      <TableCell className="text-fg-2">{tier.realBenchmark}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/04-speed-vs-compounding.svg"
                  alt="Speed vs compounding across every channel"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/05-achievable-outcomes.svg"
                  alt="What you can achieve across four revenue stages from $0 to $50K+ MRR"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/06-two-channel-stacks.svg"
                  alt="How 77% of growing startups pair two channels"
                  className="block w-full"
                />
              </figure>
            </section>

            <Separator />

            <section className="flex flex-col gap-4">
              <h2 className="text-lg font-semibold">Attention, conversion fixes, and The Capture Bridge</h2>
              <p className="max-w-prose text-sm leading-normal text-fg-2">
                Stop guessing hooks from a blank doc. Judge formats by outlier multiple (0.9x skip
                vs. 100x copy), run 100/0 proven skeletons from zero before shifting to 80/20, fix
                activation leaks inside your app, and bridge every rented feed into an owned email
                list or product account.
              </p>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/14-outlier-multiple-split.svg"
                  alt="How to find viral formats using the outlier multiple rule and 100/0 to 80/20 content split"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/09-shortform-paid-engine.svg"
                  alt="How short-form video feeds predictable paid ads"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/10-seo-community-flywheel.svg"
                  alt="The Reddit, free tool, and SEO compounding loop"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/11-conversion-multipliers.svg"
                  alt="Conversion tweaks that multiply every marketing channel"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/15-capture-bridge-and-proof.svg"
                  alt="The Capture Bridge, raw proof over polished ads, and X Cold Start boost"
                  className="block w-full"
                />
              </figure>
            </section>

            <Separator />

            <section className="flex flex-col gap-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h2 className="text-lg font-semibold">The 3-layer AI Marketing Operating System</h2>
                <Button variant="secondary" size="sm" onClick={() => setSkillOpen(true)}>
                  Open setup &amp; SKILL.md
                </Button>
              </div>
              <p className="max-w-prose text-sm leading-normal text-fg-2">
                Prompting a blank AI chat produces generic advice. Wire three open layers into
                Claude Code, Cursor, Codex, or Factory Droid so every campaign starts from real
                product context, empirical founder benchmarks, and Corey Haines&apos; 53 specialist
                skills.
              </p>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/16-ai-marketing-os.svg"
                  alt="The complete 3-layer AI marketing operating system: 7-file context, empirical SKILL.md and dataset, and 53 specialist skills"
                  className="block w-full"
                />
              </figure>

              <div className="flex flex-col gap-4">
                {AI_MARKETING_OS_LAYERS.map(layer => (
                  <Card key={layer.layer} variant="surface">
                    <CardHeader>
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <Badge variant={layer.layer === 'Layer 2' ? 'accent' : 'neutral'}>
                            {layer.layer}
                          </Badge>
                          <CardTitle>{layer.name}</CardTitle>
                        </div>
                        <span className="font-mono text-xs text-fg-3">{layer.source}</span>
                      </div>
                      <CardDescription>{layer.role}</CardDescription>
                    </CardHeader>
                    <CardContent>
                      <List>
                        {layer.items.map(item => (
                          <ListItem key={item} title={item} />
                        ))}
                      </List>
                    </CardContent>
                  </Card>
                ))}
              </div>

              <div className="flex flex-wrap items-center justify-between gap-3 rounded-panel border border-line bg-surface px-4 py-3">
                <div className="flex flex-col gap-0.5">
                  <span className="text-xs font-medium text-fg-3">
                    Install Corey Haines&apos; 53 specialist marketingskills
                  </span>
                  <code className="font-mono text-xs text-fg">{MARKETINGSKILLS_INSTALL_CMD}</code>
                </div>
                <CopyButton
                  value={MARKETINGSKILLS_INSTALL_CMD}
                  aria-label="Copy marketingskills install command"
                />
              </div>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/12-skill-dataset-workflow.svg"
                  alt="How the open-source skill and dataset turn your repo into a concrete marketing plan"
                  className="block w-full"
                />
              </figure>
            </section>
          </TabsContent>

          {/* TAB 2: ALL 16 SVGS GALLERY */}
          <TabsContent value="charts" className="flex flex-col gap-6 pt-6">
            <div className="flex flex-col gap-3">
              <h2 className="text-lg font-semibold">All 16 Lime + Geist SVGs (plus 2x PNG exports)</h2>
              <p className="max-w-prose text-sm text-fg-2">
                Every SVG embeds variable Geist and Geist Mono WOFF2 fonts directly via base64 so
                typography renders cleanly in browsers, READMEs, and design tools. Matching 2x PNGs
                live in charts/ for direct upload to X Articles and threads.
              </p>

              <Segmented
                value={chartFilter}
                onValueChange={value => setChartFilter(value as ChartFilter)}
                className="overflow-x-auto"
              >
                {(['All', 'Platforms', 'Pricing & outcomes', 'X mechanics', 'Playbooks & skill'] as ChartFilter[]).map(
                  filter => (
                    <SegmentedItem key={filter} value={filter}>
                      {filter}
                    </SegmentedItem>
                  ),
                )}
              </Segmented>
            </div>

            <div className="flex flex-col gap-6">
              {visibleCharts.map(chart => (
                <Card key={chart.id} variant="surface">
                  <CardHeader>
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <div className="flex items-center gap-2">
                        <Badge variant="accent">{chart.id}</Badge>
                        <CardTitle>{chart.title}</CardTitle>
                      </div>
                      <div className="flex items-center gap-2">
                        <Badge variant="neutral">{chart.category}</Badge>
                        <CopyButton value={chart.pngFile} aria-label={`Copy PNG path for ${chart.title}`} />
                      </div>
                    </div>
                    <CardDescription>
                      {chart.caption} · PNG: <span className="font-mono text-xs">{chart.pngFile}</span>
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                      <img src={chart.svgPath} alt={chart.title} className="block w-full" />
                    </figure>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          {/* TAB 3: X ARTICLES */}
          <TabsContent value="articles" className="flex flex-col gap-6 pt-6">
            <div className="flex flex-col gap-2">
              <h2 className="text-lg font-semibold">Three ready-to-publish X Articles</h2>
              <p className="max-w-prose text-sm text-fg-2">
                Written in a punchy, diagram-driven masterclass cadence with chart cues mapped to
                all 16 PNGs in charts/ and companion launch tweets. Full Markdown also lives in
                X_ARTICLES.md.
              </p>
            </div>

            {X_ARTICLES.map((article, index) => (
              <Card key={article.id} variant="surface">
                <CardHeader>
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex flex-wrap items-center gap-2">
                      <Badge variant={index === 0 ? 'accent' : 'neutral'}>{article.badge}</Badge>
                      <span className="font-mono text-xs text-fg-3">{article.readTime}</span>
                      <span className="font-mono text-xs text-fg-3">Cover: {article.coverChart}</span>
                    </div>
                    <CopyButton value={article.body} aria-label={`Copy ${article.title}`} />
                  </div>
                  <CardTitle>{article.title}</CardTitle>
                  <CardDescription>{article.subtitle}</CardDescription>
                </CardHeader>
                <CardContent className="flex flex-col gap-4">
                  <div className="rounded-panel border border-line bg-page p-4">
                    <div className="mb-2 flex items-center justify-between gap-2">
                      <span className="font-mono text-xs font-medium text-fg-3">
                        Companion launch tweet
                      </span>
                      <CopyButton
                        value={article.promoTweet}
                        aria-label={`Copy companion tweet for ${article.title}`}
                      />
                    </div>
                    <pre className="font-sans text-sm leading-normal whitespace-pre-wrap text-fg">
                      {article.promoTweet}
                    </pre>
                  </div>

                  <pre className="max-h-96 overflow-y-auto rounded-panel border border-line bg-page p-4 font-sans text-sm leading-normal whitespace-pre-wrap text-fg-2">
                    {article.body}
                  </pre>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          {/* TAB 4: X ALGORITHM + LIVE SCORER */}
          <TabsContent value="scorer" className="flex flex-col gap-8 pt-6">
            <section className="flex flex-col gap-4">
              <h2 className="text-lg font-semibold">Live X algorithm weights, Cold Start boost, and formats</h2>
              <p className="max-w-prose text-sm text-fg-2">
                Weights from xai-org/x-algorithm (Dec 2026) paired with 1,209 build-in-public posts.
                Copy-link shares (+20.0) and mutual-follow replies (+20.0) outweigh likes (+0.71) by
                28x. Small accounts (&lt;50K followers, &lt;200 impressions, &lt;2 hrs old) get a
                Cold Start lift to ~Slot 15 in For You; run a 60/30/10 TOF/MOF/BOF funnel.
              </p>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/07-x-algorithm-weights.svg"
                  alt="X open-source algorithm positive weights vs negative penalties"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/08-x-post-formats.svg"
                  alt="Which X post formats earn outlier reach across 1,209 posts"
                  className="block w-full"
                />
              </figure>

              <figure className="overflow-hidden rounded-panel border border-line bg-surface">
                <img
                  src="./svg/15-capture-bridge-and-proof.svg"
                  alt="The Capture Bridge, raw proof, and X Cold Start boost with 60/30/10 content funnel"
                  className="block w-full"
                />
              </figure>

              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Signal</TableHead>
                    <TableHead>Weight</TableHead>
                    <TableHead>Takeaway</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {ALGORITHM_SIGNALS.map(item => (
                    <TableRow key={item.signal}>
                      <TableCell className="font-medium">{item.signal}</TableCell>
                      <TableCell className="font-mono text-xs">
                        <Badge variant={item.direction === 'positive' ? 'accent' : 'danger'}>
                          {item.weight > 0 ? `+${item.weight}` : item.weight}
                        </Badge>
                      </TableCell>
                      <TableCell className="text-fg-2">{item.note}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </section>

            <Separator />

            <section className="flex flex-col gap-4">
              <h2 className="text-lg font-semibold">Score your draft X post</h2>
              <p className="max-w-prose text-sm text-fg-2">
                Paste a draft below to check its format multiplier, character band, opener quality,
                and target algorithm signal before posting.
              </p>

              <Segmented
                value={draftFormat}
                onValueChange={value => setDraftFormat(value as PostFormat)}
                className="overflow-x-auto"
              >
                {(Object.keys(FORMAT_MULTIPLIERS) as PostFormat[]).map(key => (
                  <SegmentedItem key={key} value={key}>
                    {FORMAT_MULTIPLIERS[key].label} ({FORMAT_MULTIPLIERS[key].multiple})
                  </SegmentedItem>
                ))}
              </Segmented>

              <Field>
                <FieldLabel htmlFor="draft-post-input">Draft post</FieldLabel>
                <Textarea
                  id="draft-post-input"
                  rows={6}
                  value={draftText}
                  onChange={event => setDraftText(event.target.value)}
                  placeholder="Write your opening hook and body..."
                />
                <FieldDescription>
                  {draftText.trim().length} characters · Target signal: {audit.targetSignal}
                </FieldDescription>
              </Field>

              <Card variant="surface">
                <CardHeader>
                  <div className="flex items-center justify-between gap-2">
                    <CardTitle>Distribution score</CardTitle>
                    <Badge variant={audit.score >= 75 ? 'accent' : 'neutral'}>
                      {audit.score} / 100
                    </Badge>
                  </div>
                  <CardDescription>Target signal: {audit.targetSignal}</CardDescription>
                </CardHeader>
                <CardContent className="flex flex-col gap-4">
                  <Progress value={audit.score} label="Overall readiness" valueText={`${audit.score}%`} />
                  <div className="flex flex-col gap-2">
                    {audit.checks.map(check => (
                      <div
                        key={check.title}
                        className="flex items-start justify-between gap-3 rounded-panel border border-line bg-page p-3"
                      >
                        <div className="flex flex-col gap-0.5">
                          <span className="text-sm font-medium text-fg">{check.title}</span>
                          <span className="text-xs text-fg-2">{check.detail}</span>
                        </div>
                        <Badge
                          variant={
                            check.status === 'pass'
                              ? 'accent'
                              : check.status === 'fail'
                                ? 'danger'
                                : 'neutral'
                          }
                        >
                          {check.status}
                        </Badge>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </section>
          </TabsContent>

          {/* TAB 5: COPY-READY X POSTS */}
          <TabsContent value="posts" className="flex flex-col gap-6 pt-6">
            <div className="flex flex-col gap-2">
              <h2 className="text-lg font-semibold">Six copy-ready launch posts</h2>
              <p className="max-w-prose text-sm text-fg-2">
                Each post pairs directly with high-resolution PNGs from our 16 charts in charts/ and
                avoids bare leading numbers, standalone questions, and fluff.
              </p>
            </div>

            {LAUNCH_POSTS.map(post => (
              <Card key={post.title} variant="surface">
                <CardHeader>
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <CardTitle>{post.title}</CardTitle>
                    <CopyButton value={post.body} aria-label={`Copy ${post.title}`} />
                  </div>
                  <CardDescription>
                    Attach: <span className="font-mono text-xs">{post.attach}</span>
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <pre className="rounded-panel border border-line bg-page p-4 font-sans text-sm leading-normal whitespace-pre-wrap text-fg">
                    {post.body}
                  </pre>
                </CardContent>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      </main>

      <Sheet open={skillOpen} onOpenChange={setSkillOpen}>
        <SheetContent>
          <SheetHeader>
            <SheetTitle>AI Marketing OS: skill, dataset &amp; 53 modules</SheetTitle>
            <SheetDescription>
              Combine your 7-file business context, our empirical SKILL.md + data/, and Corey
              Haines&apos; 53 specialist marketingskills inside Claude Code, Cursor, Codex, or
              Factory Droid.
            </SheetDescription>
          </SheetHeader>
          <SheetBody className="flex flex-col gap-4">
            <div className="flex flex-col gap-2 rounded-panel border border-line bg-surface p-3">
              <div className="flex items-center justify-between gap-2">
                <span className="font-mono text-xs text-fg-3">
                  Layer 3: coreyhaines31/marketingskills
                </span>
                <CopyButton
                  value={MARKETINGSKILLS_INSTALL_CMD}
                  aria-label="Copy marketingskills install command"
                />
              </div>
              <code className="font-mono text-xs text-fg">{MARKETINGSKILLS_INSTALL_CMD}</code>
            </div>

            <div className="flex items-center justify-between gap-2">
              <span className="font-mono text-xs text-fg-3">Layer 2: SKILL.md (quick copy)</span>
              <CopyButton value={AGENT_SKILL_TEXT} aria-label="Copy SKILL.md" />
            </div>
            <pre className="overflow-x-auto rounded-panel border border-line bg-surface p-4 font-mono text-xs leading-normal whitespace-pre-wrap text-fg">
              {AGENT_SKILL_TEXT}
            </pre>
            <p className="text-xs leading-normal text-fg-2">
              Pair with data/stories.json, data/stats.json, and data/x_algorithm_and_formats.json
              plus your 7 context files (product.md through experiments.md) so every channel pick,
              cost band, outlier audit, and X draft stays grounded in real numbers.
            </p>
          </SheetBody>
          <SheetFooter>
            <SheetClose>
              <Button variant="secondary" size="sm">
                Close
              </Button>
            </SheetClose>
          </SheetFooter>
        </SheetContent>
      </Sheet>
    </div>
  );
}
