# Human-Crafted Web Design Playbook

Distilled from live visual & architectural analysis of renowned human-crafted websites (`stripe.com`, `linear.app`, `rauno.me`, `usgraphics.com`, `teenage.engineering`, `basecamp.com`, `karrisaarinen.com`, `craigmod.com`, `frankchimero.com`, `are.na`, `deadsimplesites.com`, `minimal.gallery`).

Use this playbook in **Phase 3** to pick an authentic direction and in **Phase 4** to apply universal craft details.

---

## 1. Choose One Human Archetype (Never Default to One Look)

Pick the archetype that genuinely fits the product's domain, audience, and content density. Do **not** mix incompatible archetypes randomly.

### A. Architectural Grid / Swiss
*Best for: Fintech, developer platforms, B2B infrastructure, API docs, data products.*
*Reference feel: Stripe, Dead Simple Sites.*
- **Surface**: Crisp off-white (`#ffffff` / `#f7f9fb`) or deep neutral slate with exposed `1px` structural grid rails (`#e5e9f0` / `rgba(255,255,255,0.08)`).
- **Typography**: Clean grotesk sans + monospace for live telemetry, code, and tabular numbers. Inline 2-tone headline weight/ink shift (dark primary phrase + muted secondary clause) instead of gradients.
- **Layout**: Asymmetric `2:1` and `3:1` compartments bounded by shared hairlines (zero floating drop-shadow cards).
- **Visuals**: Tactile, domain-accurate live DOM product fragments or crisp vector diagrams — zero stock icons-in-boxes.

### B. Restrained Dark Utility
*Best for: Pro productivity software, developer tools, issue trackers, editors, creative tools.*
*Reference feel: Linear (modern), Minimal Gallery.*
- **Surface**: Controlled stepped charcoal (`#08090a` -> `#0f1012` -> `#17181b`), **zero purple/cyan radial glows**, subtle `1px rgba(255,255,255,0.08)` borders.
- **Typography**: Left-aligned, tight-tracked neutral sans (`-0.025em` to `-0.035em` on large headings), quiet 2-line muted subhead, whisper-quiet inline text links (`Read changelog ->`) instead of stacked pill CTAs.
- **Layout**: Generous breathing room leading directly into real interactive product DOM UI (no fake macOS 3-dot window frames).
- **Motion**: Fast, crisp `150ms` ease-out transitions; high-precision keyboard/hover focus states.

### C. Editorial / Print Broadsheet
*Best for: Publications, essays, books, personal portfolios, studios, consumer culture, storytelling brands.*
*Reference feel: Craig Mod, Basecamp, Are.na.*
- **Surface**: Warm paper tones (`#faf8f5`, `#f4f1ea`) or stark editorial white separated by `1px` solid ink rules (`#1a1a1a` or `rgba(0,0,0,0.14)`).
- **Typography**: Real literary serif (`Newsreader`, `Source Serif 4`, `Literata`, `EB Garamond`, `Instrument Serif` for prose/display ONLY—never dashboard metrics) paired with humanist sans or crisp monospace captions. Old-style figures in prose, narrow reading columns (`58ch–68ch`), genuine footnotes or down-scaled parenthetical asides.
- **Layout**: Asymmetric 2-column splits, unboxed horizontal rows, full-bleed real photography, staggered grids, and generous margins. No boxed feature cards.

### D. Industrial / Technical Spec-Sheet
*Best for: Hardware, audio/music tools, scientific instruments, engineering tools, open-source utilities.*
*Reference feel: U.S. Graphics Company, Teenage Engineering.*
- **Surface**: Drafting-paper grey (`#ececec` / `#ebebeb`) framing `1px`-bordered `#ffffff` spec sheets, OR pure `#000000` studio void framing dramatic physical hardware photography.
- **Typography**: Utilitarian technical grotesk + monospace spec tables (`IBM Plex Mono`, `JetBrains Mono`, `Space Mono`), explicit version/build telemetry, crisp uppercase technical labels (`44.1 KHZ`, `REV 2.4`), `0px`–`3px` sharp corners.
- **Layout**: Ruled multi-row specification tables, stippled/dashed dividers, registration crosshairs, bespoke hairline vector schematics (never Lucide icon packs).

### E. Quiet Craft / Anti-Hero Minimal
*Best for: Personal sites, indie software, research labs, directories, calm knowledge tools.*
*Reference feel: Karri Saarinen, Frank Chimero, Are.na.*
- **Surface**: Opinionated single matte tone (warm olive-charcoal `#363a35`, architectural stone `#ebebeb`, or pure `#ffffff`) with **>50% intentional negative space**.
- **Typography**: Radical restraint — **no giant `64px` hero `<h1>` at all**. Hierarchy achieved through weight, color value, indentation, hanging year/label rails, and vertical rhythm at near-uniform body scale (`15px–18px`).
- **Layout**: Single narrow column (`520px–640px`) or simple 2-column index. Zero cards, zero borders, zero badges, zero hero banners. Custom small typographic markers (`∴`, `↗` strictly on external links).

### F. Tactile Warm Human
*Best for: Collaboration apps, small-team SaaS, community tools, hospitality, food, local/independent services.*
*Reference feel: Basecamp, indie web craftsmanship.*
- **Surface**: Warm cream/sand canvas (`#fcfaf7`), earthy high-contrast ink (`#1c1917`), single confident warm accent (terracotta, forest, cobalt, or vermilion).
- **Typography**: Chunky friendly grotesk or warm display serif paired with legible humanist sans; conversational, candid, unvarnished human copy.
- **Layout**: Real lived-in product collages, candid photography of real people/artifacts, honest plain-English explanations instead of corporate pitch decks.

---

## 1.5 Proven Human Hero Architectures (Audited Across 10 Category Leaders)

Never fall back to a centered shadcn stack OR a 50/50 split with 3 toy CSS cards in a beige drafting box. Choose one of the four hero architectures observed across `mercury.com`, `ramp.com`, `attio.com`, `raycast.com`, `wise.com`, `resend.com`, `clerk.com`, `vercel.com`, `framer.com`, and `brex.com`:

1. **Bottom-Bleeding Full-Width Product Canvas** (*Attio, Clerk, Framer, Linear*):
   - Clean crisp `#FFFFFF` or deep `#000000` top zone holding a tight-tracked neo-grotesque headline, concise copy, and primary conversion action (zero eyebrow pill, zero 3-column mini-facts strip).
   - Directly below, a wide (`1200–1360px`) high-density real software workspace (real sidebar, toolbar, multi-column data table or interactive tabs, realistic non-cliché entities) rises from the lower half and **bleeds cleanly off the bottom edge of the viewport** over a subtle tinted or micro-fluted stage.
2. **Studio Hardware / Editorial Atmosphere Scene** (*Mercury, Ramp, Brex, Resend*):
   - Full-bleed studio photography, surreal editorial landscape, or studio-lit 3D physical object (matte payment card on reader, brushed hardware sculpture) blending edge-to-edge into a decisive `#FFFFFF` or `#000000` ground. Generate bespoke imagery with an image tool when available rather than simulating complex scenes with cartoon SVGs.
3. **Immediately Usable Functional Tool** (*Wise*):
   - Put the product's core utility directly in the hero (e.g., live currency converter, interactive estimator) with commanding oversized tabular numerals and bold brand color discipline.
4. **Radical Architectural Space / Shader Art** (*Vercel, Raycast*):
   - 50–65% deliberate blank space on stark monochrome `#FAFAFA` or `#070709`, anchored by one unmistakable geometric mark or bespoke shader light treatment and minimal crisp typography (even regular `400` weight headlines with zero subhead).

**Ground & Conversion Discipline (SaaS / Fintech / Devtools)**:
- Use decisive grounds: crisp `#FFFFFF` daylight, deep `#000`/`#070709` obsidian, or full-bleed imagery. **Never default to warm beige `#f5f4ed` + terracotta `#c44d24` + italic-serif-word** on software/fintech sites (that is AI Slop 2.0 / "Claude-core").
- Put release announcements in a slim top bar above the nav (or omit) — not a pill badge directly above the H1.
- Match conversion UI to the domain: inline work-email capture (`[Work email] [Get started]`) for B2B/fintech; OS download or CLI/prompt copy for devtools.

---

## 2. Universal Craft Rules (Apply Across Every Archetype)

### Color, Surface & Tactile Materiality
- **Tinted Neutrals (OKLCH / Hue-Shifted)**: Mix 1–3% of the brand/canvas temperature into grays (warm stone `#f7f5f2` / `#1c1917`, cool slate `#f6f8fa` / `#0f172a`, olive `#363a35`). Avoid raw `#000000` on `#ffffff` unless deliberately executing stark brutalist/hardware studio photography.
- **Hairline Borders & Dark Catch-Lights**: Use translucent `1px` hairlines (`rgba(0,0,0,0.08)` light, `rgba(255,255,255,0.08)` dark) and `-1px` inset outlines (`outline: 1px solid rgba(0,0,0,0.08); outline-offset: -1px;`) on images so light edges never bleed into light backgrounds. On dark active rows, buttons, or tactile cards, a whisper-subtle top edge highlight (`inset 0 1px 0 rgba(255,255,255,0.10)`) adds physical depth without synthetic glow.
- **Keep Chrome Quiet, Invest Richness in 1–2 Focal Pieces**: Removing AI slop does **not** mean stripping the interface into a sterile wireframe. Keep structural chrome calm, then concentrate color, lighting, and material craft into one or two subject-grounded focal points (such as a tactile rendered payment/device object, a thoughtfully color-encoded primary chart, bespoke technical illustration, or authentic photography).
- **Preserve Genuine Brand DNA**: Before redesigning, separate arbitrary AI defaults from intentional human choices. Keep existing non-slop brand colors, thoughtful styling details, and working visual motifs—upgrade their craft rather than erasing personality.
- **Layered Shadows**: Never use a single muddy `shadow-md`. When elevation is truly needed, layer a tight contact shadow + soft ambient shadow:
  ```css
  box-shadow:
    0 1px 1px rgba(0, 0, 0, 0.04),
    0 4px 12px rgba(0, 0, 0, 0.06);
  ```
- **WCAG AA+ Contrast**: Verify primary text `>= 7:1` where possible, secondary/muted text `>= 4.5:1`, and interactive borders/icons `>= 3:1` in both light and dark themes.

### Anti-Wireframe Guardrails (Craft != Sterile Minimalism)
De-slopifying often over-swings into lifeless, flat grey wireframes. Guard against all four failure modes:
1. **Flat Box Syndrome**: Identical grey cards with tiny text and basic flat bar charts feel like an unstyled admin boilerplate, not human craft. Introduce subtle surface bevels/top specular highlights on active controls, asymmetric card proportions, and tactile materiality.
2. **Dead Screen Voids, Abrupt Cutoffs & Hollow Stretched Frames**: Never cap an app canvas narrowly against the left edge so 30–40% of a wide monitor sits empty, and never let a hero stage end abruptly above a blank white strip on `1920×1080` monitors. Conversely, don't blindly stretch an app preview card with `flex: 1` so its bottom 200px turns into hollow empty white space — give standalone heroes **intentional bottom closure**: pair a framed or softly bottom-feathered preview stage with a grounded quiet footer/trust bar (`1px` top hairline, crisp factual metadata) anchored cleanly to the viewport floor.
3. **Sloppy Control Centering & Cascade Bugs**: Never set a fixed `height` on a `<span>` or button without `display: inline-flex; align-items: center; justify-content: center; line-height: 1;`. Always declare `@media (max-width: ...)` rules *after* base class declarations so responsive hides are never silently overridden.
3. **Missing Visual Focal Piece**: Slop puts color and light on *chrome*; human craft strips it from chrome and concentrates it into **1–2 memorable focal objects** (e.g., a tactile metallic card/device rendered in code next to a key figure, a rich color-encoded spline/data graphic whose hues tie back to sidebar categories, or real photography).
4. **Timid Type Scale**: Don't shrink headings (`22px`) and figures down so far that the interface loses presence. Give primary page headers (`28–36px`) and key numbers (`28–36px`) confident visual weight paired with generous inner card padding (`20–24px`).

### Functional Iconography Craft
- **Refine Icons Instead of Deleting Useful Wayfinding**: Human-designed web apps still use icons extensively for navigation, search, toolbars, breadcrumbs, and actions—they simply avoid emojis (`🏠`, `🚀`), neon icon tiles, and decorative clutter on every heading.
- **One Family, One Stroke, One Optical Column**: Commit to a single line-icon set at a uniform size (`15–18px`) and stroke (`1.5px`). Let icons inherit muted/secondary text color (use tiny `6–8px` semantic dots—not multicolored icons—when categories need color coding), and give every icon slot identical width and gap (`8–10px`) so adjacent labels form a crisp vertical axis.

### Typography & Reading Rhythm
- **Optical Tracking**: Tighten display headings (`-0.025em` to `-0.04em`), leave body neutral (`0`), loosen tiny uppercase labels (`+0.06em` to `+0.1em`).
- **Line Wrapping**:
  - Headings, titles, and captions: `text-wrap: balance;`
  - Body paragraphs: `text-wrap: pretty;`
- **Reading Measure**: Cap prose paragraphs at `58ch`–`72ch` (`max-w-prose`). Never let paragraphs span `1200px`.
- **Vertical Rhythm**: Give headings **more space above than below** (e.g., `mt-12 mb-3`, never equal `my-6`) so they visually belong to the content they introduce.
- **Tabular Numerals**: Apply `font-variant-numeric: tabular-nums` (`tabular-nums`) to every counter, price, KPI, timestamp, and table column so digits align vertically and never jitter on update.

### Geometry & Optical Alignment
- **Radius Restraint (Less Rounding, Not Zero Everywhere)**: AI defaults to puffy `16px–28px` (`rounded-2xl`/`rounded-3xl`) boxes and `rounded-full` pills on navbars, buttons, and badges. Dial rounding *down*, don't blindly zero it out unless the brand is strictly brutalist/industrial: warm, editorial, and consumer products usually feel best with restrained tactile radii (`3–4px` checkboxes/inner frames, `6px` buttons/inputs, `8–10px` outer containers). Reserve `0px` for Swiss/industrial/editorial-print intent, and `rounded-full` strictly for avatars or tiny status dots.
- **Concentric Border Radius**: Whenever a rounded box sits inside a padded rounded container:
  `R_outer = R_inner + padding` (or `R_inner = max(0, R_outer - padding)`). Never set equal `rounded-xl` on both parent and child.
- **Optical Alignment over Math**:
  - Buttons with leading/trailing icons: trim padding by `2px–4px` on the icon side so text + icon look balanced.
  - Play triangles and arrows inside circles: nudge `1px–2px` toward visual center of mass.
  - Inline icons beside text: align to cap-height/x-height visually (`translate-y-[0.5px]` or `flex items-center` with matched `line-height`), not blindly to bounding box.

### Motion & Interaction Physics
- **Immediate First Paint**: Above-the-fold hero content, CTAs, and primary visuals must load at `opacity: 1` immediately. Never hide critical sections behind scroll triggers that can stall at `opacity: 0`.
- **Calibrated Timings**:
  - Hover / color / border micro-feedback: `120ms–180ms` `cubic-bezier(0.2, 0, 0, 1)`
  - Dropdowns, popovers, drawers: `180ms–240ms` ease-out (fast start, crisp settle — never linear, never elastic bounce)
  - Active press state: subtle `active:scale-[0.98]` or background darken, not card-wide hover zoom.
- **Interruptible & Accessible**: Honor `@media (prefers-reduced-motion: reduce)` by collapsing transforms to instant or opacity-only transitions.

### Copywriting Like a Real Person
- **Cut 30–50% of words** from AI-generated copy. Replace abstract claims with concrete nouns and verbs.
- **Before (AI)**: *"Supercharge your workflow with seamless AI-powered analytics — unlock actionable insights at a glance."*
- **After (Human)**: *"Drop in a CSV and query your revenue cohorts in plain SQL or English."*
- **Specificity Builds Trust**: Name real constraints, real units, real workflows. Admit trade-offs instead of promising perfection.
- **Clean Micro-Copy**: Friendly, direct error messages that explain *what happened* and *how to fix it*; empty states with one clear next action; zero exclamation-mark cheerleading (`"Welcome back! 🚀"` -> `"Recent projects"`).
