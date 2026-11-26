# Vibe-Coded / AI Slop UI Catalog

Field-verified catalog of visual, structural, typographic, copywriting, and engineering tells observed across AI-generated frontends (v0, Lovable, Bolt, Cursor, Claude/LLM scaffolds).

---

## 1. Phase-1 Classic AI Slop (Neon SaaS Monoculture)

| Tell | Exact Code / Visual Signature | Why It Screams "AI" | Human Replacement |
| :--- | :--- | :--- | :--- |
| **Indigo-to-Purple/Cyan Gradient** | `from-indigo-500 via-purple-500 to-cyan-500`, `bg-[#030712]` + purple accent | Tailwind 2022–2024 default statistical median. | Solid tinted neutral canvas + max 1 restrained brand accent. |
| **Floating Glow Orbs** | `absolute ... rounded-full blur-3xl opacity-20 bg-purple-500` behind hero | Cheap synthetic depth crutch; distracts from content. | Delete orbs. Create depth via stepped neutral surfaces, `1px` hairlines, or real imagery. |
| **Gradient Text Headings** | `bg-gradient-to-r ... bg-clip-text text-transparent` on `<h1>` | Visually noisy, hurts contrast, instant LLM giveaway. | High-contrast solid ink (or deliberate 2-tone ink shift like Stripe's navy -> slate). |
| **Glassmorphism Overload** | `bg-white/5 backdrop-blur-md border-white/10` on content cards | Used everywhere instead of only floating overlays; looks muddy. | Solid stepped surfaces (`#08090a` -> `#0f1011` -> `#17181a` or warm off-whites). Reserve blur strictly for sticky overlays/command palettes. |
| **Card-in-Card Nesting** | Rounded bordered card containing smaller rounded bordered cards | Flattens visual hierarchy and wastes padding. | Unbox inner groups; separate with spacing, alignment, or subtle `1px` rules. |
| **3-Column Icon-in-Box Grid** | 3 identical cards: `[p-2 rounded-lg bg-accent/10 <Icon/>]` + bold title + 2 lines slate text | The #1 structural AI template; treats all information as equal weight. | Vary presentation: split list, spec table, editorial offset, or prose + live product fragment. Remove tinted icon-box filler; keep clean unboxed `1.5px` line icons only where they genuinely aid scanning. |
| **Sparkle / Emoji Pills** | `✨ AI-Powered`, `🚀 Launch Faster`, `<Sparkles />` inside rounded pill badges, emoji nav icons (`🏠`, `📥`, `💰`) | Reflexive AI "magic" trope and toy-like emoji chrome. | Remove decorative pills; replace functional emoji nav/action icons with one unified `15–18px` `1.5px`-stroke line-icon set in muted text ink. |
| **Bouncy Hover Zoom** | `hover:scale-105 transition-all duration-300` on cards/buttons | Cartoonish, layout-jiggling, screams boilerplate. | `transition-colors duration-150` or subtle hairline/background step. |
| **Side-Tab Accent Borders** | `border-l-4 border-indigo-500` on cards, callouts, or testimonials | Dated bootstrap/AI callout crutch. | Clean `1px` full perimeter hairline or unbordered typographic callout. |
| **Pure `#000` / `#fff` Contrast** | Raw `#000000` text on `#FFFFFF` or vice-versa with heavy `shadow-md` | Feels harsh and digital-plastic. | Tinted neutral ramp (warm stone, cool slate, olive-charcoal, off-black `#0a0a0b` / off-white `#fafaf9`). |
| **Over-Rounded "Bubble-Wrap" UI** | `rounded-2xl` / `rounded-3xl` on every card/section + `rounded-full` on navbars, buttons, badges, inputs + equal `rounded-xl` nested inside `rounded-xl` | Looks puffy, toy-like, and inflated; destroys edge precision and creates pinched non-concentric corners. | Tighten radii to `0px`–`6px` (or `8px` max on large outer shells), drop floating pill navbars & pill-everything CTAs, and enforce `R_outer = R_inner + padding`. |

---

## 2. Phase-2 Modern Vibe-Coded Slop (2025–2026 Wave)

AI tools learned to drop purple gradients and now converge on a **second monoculture**: cloned shadcn/ui shells + fake "editorial" styling.

| Tell | Exact Visual / Structural Signature | Why It Looks Synthetic | Human Replacement |
| :--- | :--- | :--- | :--- |
| **Verbatim shadcn Hero Stack** | `[Tinted Announcement Pill] -> [Centered Tight-Tracked H1 w/ colored last word on line 2] -> [2-line gray sub] -> [Solid Pill CTA + Outline CTA] -> [Faint "No credit card required"]` | Identical across thousands of Bolt/Lovable/v0 sites. | Choose an opening dictated by the product: left-aligned asymmetric hero, typographic index, split product view, or editorial header without pills/micro-reassurance clutter. |
| **Duplicated Nav + Hero CTAs** | `View demo` + `Get started` in top-right header, immediately repeated 200px below in hero | Signals zero editorial editing; looks cluttered and anxious. | Keep header navigation quiet (text links + at most 1 quiet sign-in/action) so the primary page CTA owns the focus. |
| **Template-Title-as-H1** | `<h1>Product Analytics</h1>`, `<h1>Lead Manager</h1>`, `<h1>Acme Landing Page</h1>` | Literal prompt echo instead of human communication. | Write a concrete, specific headline stating the actual craft, outcome, or point of view. |
| **Fake Editorial Mashup** | `Instrument Serif` slapped onto dashboard KPI digits (`$52.7K`), or AI-illustrated sunset scenery behind a B2B SaaS hero | Cargo-culting taste without coherence between aesthetic and function. | Use tabular sans/mono for data & KPIs; use photography/illustrations that authentically belong to the product's world. |
| **macOS 3-Dot Mockup Chrome** | Red/yellow/green dots (`● ● ●`) header bar wrapping a fake dashboard card | Everyone recognizes this as a generic template wrapper. | Show the actual UI surface directly, framed with a crisp `1px` hairline or realistic architectural matting—no fake OS traffic lights. |
| **Decorative Numbering & Slash Labels** | `// Key Features //`, `// Benefits //`, `01 / 02 / 03 / 04 / 05 / 06` above unordered cards, tiny `↗` arrows on non-links | Decorative "tech-chic" filler with zero semantic sequence. | Plain section headings; reserve numbers strictly for real sequential steps and `↗` strictly for external links. |
| **Anti-Slop Performative Brag** | Footer/section copy bragging *"One color. No gradients."* while using the exact bento-grid + 3-dot dashboard template | Irony giveaway of prompt-engineered AI output. | Let restraint speak silently. Never announce your aesthetic in UI copy. |

---

## 2B. AI Slop 2.0 — The "Claude-Core" Trap (2025–2026 Anti-Slop Monoculture)

When agents ban purple gradients without deeper design discipline, they snap directly into a **second unmistakable AI attractor**:

| Tell | Exact Visual / Structural Signature | Why It Still Screams "AI" | Human Replacement |
| :--- | :--- | :--- | :--- |
| **Warm Beige + Terracotta Default** | Parchment/cream canvas (`#f5f4ed`, `#f6f4ef`, `#faf7f2`) paired with burnt terracotta (`#c44d24`, `#c96442`) on a SaaS, fintech, or devtool site | Became Claude's signature default "good taste" palette; instantly clocked as AI in 2026. | Match ground to the product category: crisp `#FFFFFF` daylight, deep `#000`/`#09090b` obsidian, or full-bleed photography for SaaS/fintech/devtools. Reserve warm paper strictly for genuine print, publishing, food, or hospitality. |
| **Serif Headline w/ One Italic Accent Word** | `Newsreader` or `Instrument Serif` H1 where one verb is italicized & colored (`Invoicing that *settles* before you follow up`) | #1 typographic cliché of AI-generated "editorial" landing pages. | Use tight-tracked geometric/neo-grotesque sans (often regular 400–500 weight, e.g., Ramp/Vercel) for product sites; if using a serif, set it upright with genuine typographic discipline (e.g., Resend on pure black). |
| **Toy CSS Widget Collage in a Box** | 2–3 miniature CSS cards (mini invoice + mini bar chart + tiny black card) tucked inside a padded beige/grey drafting-grid container next to the headline | Looks like a synthetic prompt demo, never a real product. | Use a real hero visual architecture: full-width high-density app canvas bleeding off the bottom edge (Attio/Clerk/Linear), photorealistic studio hardware/scene (Mercury/Ramp/Brex/Resend), a live interactive tool (Wise), or bold architectural space (Vercel/Raycast). |
| **Hero 3-Column Mini-Facts Strip** | Three symmetrical mini-blurbs (`Direct bank rails \| Ledger matching \| Quiet reminders`) crammed directly beneath the hero CTA buttons | Reflexive LLM filler trying to pad an empty hero column. | Delete completely. Let headline, 1–2 line subhead, and primary conversion affordance stand cleanly above the fold. |
| **Status-Dot + Monospace Tag Spam** | Repeating tiny colored dots (`•`) + monospace tags (`• v2.0 ...`, `• Active`, `• Paid`) 3+ times inside one viewport | Artificial "technical polish" tell across AI SaaS sites. | Put release notes in a slim full-width top bar above the nav (or omit); use status dots sparingly only inside real data tables/live telemetry. |
| **Generic Dual-Button Default** | Always outputting `[Start free →] [Watch demo]` regardless of industry | Ignores how real products convert users. | Use domain-native affordances: inline work-email capture (fintech), live calculator (FX/pricing), OS-detected download or `Copy prompt` (devtools). |

---

## 3. Synthetic Dashboard & Data-Viz Tells

Observed repeatedly in vibe-coded internal tools and SaaS previews:
- **4 Identical KPI Cards**: Exact same box size, padding, font size, and layout for every metric, giving zero visual priority.
- **All-Green Positive Delusions**: Every single KPI trending upward (`+14.2%`, `+8.6%`, `+5.1%`, `+11.0%`) — real businesses have mixed metrics and trade-offs.
- **Cloned Sparklines & Mystery Dots**: Identical SVG curve repeated across cards, or tiny colored dots (`●` emerald/cyan/amber) in card corners with no legend.
- **Impossible Math**: E.g., `39 total events` paired with `$52.7K revenue` or percentages that don't sum to 100%.
- **Stalled / Clipped Charts**: Recharts/Chart.js graphs frozen partway across the x-axis, clipped right-edge timestamps, or zero hover/keyboard/mobile accessibility.
- **Fake Loading Skeletons**: Artificial `setTimeout` skeleton screens over static client-side demo data.

---

## 4. Copywriting & Fake Entity Tells

### Buzzword & Cadence Giveaways
- **Hollow Verbs & Adjectives**: *Supercharge, Seamless, Seamlessly, Unlock, Elevate, Empower, Transform, Streamline, Effortless, Cutting-edge, Game-changing, Revolutionary, Next-generation, Holistic, Synergy, Robust*.
- **Formulaic Headlines**: *"Say goodbye to..."*, *"It's not just X, it's Y"*, *"Built for modern teams"*, *"Your X, at a glance"*, *"Everything you need to..."*, *"Simple, transparent pricing"*, *"Know your numbers before anyone else does"*, *"Answers without the X"*.
- **Em-Dash Spam**: Overusing `—` in headlines, subtitles, and card descriptions (*"Build faster — scale smarter — ship globally"*).
- **Fake Reassurance & Inflated Proof**: *"Trusted by 10,000+ / 12K+ teams worldwide"*, *"No credit card required. Cancel anytime."* when unearned.

### The AI Fake-Name & Company Pool
Independent AI apps repeatedly draw from the exact same tiny name/brand pool — replace or remove all of these:
- **People**: *Maya Lindqvist, Aisha/Daniel Okafor, Sophia Martinez, Elena Vance, Marcus Vance, Liam Chen, Priya Raman, Sarah Jenkins, Alex Rivera, Jordan Taylor, Ethan Brooks, Chloe Bennett*.
- **Companies**: *Meridian, Vertex, Voltaic, Strata, Orbital, Cortex, Nimbus, Hextech, Quanta Labs, Northwind, Verdant, Solaris, Cobalt Robotics, Apex, Lumina, Aether, Nexus, Nova, Zenith, Prism, Canopy / Bloom / Thrive / Cultivate / Harvest, Acme*.
- **Monogram Avatar Clones**: 3-column testimonials using flat colored 2-letter circles (`ML`, `DO`, `PR`) or duplicated testimonials repeated across cards.

---

## 5. Broken Vibe-Coded Engineering Tells

A site immediately feels vibe-coded when polish breaks down under real interaction:
1. **Scroll-Reveal Blackouts (`opacity: 0` Traps)**: Framer Motion `whileInView` or IntersectionObserver sections stuck invisible, or hero elements loading washed out at 15–35% opacity.
2. **Desktop Hamburger Bug**: Rendering mobile `☰` nav trigger at `1280px+` desktop widths.
3. **Dead Chrome**: Footer with 15+ links all pointing to `#`; toolbars of 8 unlabeled bare icons; buttons with empty `onClick` handlers.
4. **Contrast Failures**: Dark gray text on `#000` black secondary buttons, or ultra-pale gray micro-copy on `#fff` white.
5. **Broken Hotlinks & Typos**: Broken third-party favicons (`notion.so/favicon.ico`), mismatched brand favicons, failed video MP4s, typos baked into images (`Business Accont`, `2 th Floor`, `Head Quarter:`).
6. **Builder Watermarks**: Floating `"Edit with Lovable"`, `"Built with Bolt"`, `"Made with v0"` corner pills left in production code.
7. **Happy-Path-Only Forms**: Missing `<label htmlFor>`, wrong mobile `inputmode`, toast-only errors that vanish, form state cleared on submit failure, double-submit bugs.
