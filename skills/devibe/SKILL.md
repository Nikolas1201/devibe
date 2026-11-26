---
name: devibe
description: >-
  Automatically use whenever creating, designing, redesigning, editing, or reviewing ANY
  website, landing page, web app, dashboard, or frontend UI (HTML, CSS, Tailwind, React,
  Next.js, Vue, Svelte) — as well as when asked to "devibe", "make this look human-made",
  "de-slopify", or remove the AI/vibe-coded look. Prevents Wave-1 neon AI slop and Wave-2
  "Claude-core" defaults from the first line of code, audits existing UIs with a 35-rule
  static scanner + live DOM craft check, and ships serious, human-crafted interfaces.
---

# Devibe

Build every new website or web app with genuine human design craft from the first line of code — and strip every detectable trace of vibe-coded / AI-generated UI ("AI slop" and Wave-2 "Claude-core") out of existing frontends.

Do **not** replace one AI template with another "minimalist" template. Every product has a real domain, audience, and content shape — derive layout, typography, surface system, and voice from the product itself.

## Workflow

Execute these 6 phases in order. Do not skip directly to CSS tweaks before auditing the whole site and committing to a coherent art direction.

### Phase 1: Mechanical & Manual Slop Audit

1. Run the bundled static scanner against the project root to get a line-numbered inventory of vibe-coded patterns:
   ```bash
   python scripts/scan_vibe_slop.py <project-root>
   ```
   (Script path relative to this skill: [scan_vibe_slop.py](./scripts/scan_vibe_slop.py))
2. Read [slop-catalog.md](./references/slop-catalog.md) and manually audit every page, layout, component, stylesheet, and copy file for structural and visual tells that regex cannot catch:
   - Cloned shadcn/v0/Lovable hero stack (announcement pill -> centered tight H1 with colored orphan word -> 2-line gray subtitle -> dual solid/ghost pill CTAs -> micro-reassurance -> macOS 3-dot mockup).
   - Duplicated nav + hero CTAs, or literal product/template name used as the hero `<h1>`.
   - Formulaic vertical assembly line (Hero -> fake grayscale logo bar -> 3-column icon-in-box cards -> bento grid -> 3-column monogram testimonials -> 3-tier pricing with "Most Popular" ring -> bloated `#` footer).
   - Uniform KPI grids (4 identical cards, all-green upward deltas, copied sparkline paths, numbers that contradict each other).
   - Card-in-card nesting, glassmorphism on content cards, decorative `01`–`06` numbering, `// Section //` slash labels, pointless corner `↗` arrows.
   - Fake "editorial" slop (e.g., `Instrument Serif` slapped onto dashboard KPIs, arbitrary AI-illustrated scenery behind a B2B SaaS hero).
   - Contrast failures, broken responsive nav (hamburger showing on desktop), dead `href="#"` links, and `opacity: 0` scroll-reveal traps.

### Phase 2: Live Visual Inspection (When Runnable)

If the app has a dev server or preview URL and browser tooling is available:
1. Inspect both **desktop (`1280×800` or `1440×900`)** and **mobile (`390×844`)** viewports.
2. Scroll the entire page top-to-bottom. Flag any section stuck at `opacity: 0`, washed-out hero elements on initial load, clipped chart axes, horizontal overflow, broken images/favicons, or desktop hamburger menus.
3. Click interactive controls (tabs, drawers, modals, forms, links) to catch dead handlers, state amnesia, or fake skeleton loaders on static data.

### Phase 3: Triage & Commit to a Human Art Direction

Before editing, assess how much of the existing UI is genuine **brand DNA** vs. **AI slop**:
- Preserve any existing intentional styling, real brand color, tasteful iconography, or bespoke product visuals that already read as human-made. If a screen only has light slop, polish surgically instead of tearing down good work.
- Do **not** over-correct into dry, austere monochrome wireframes. Keep navigation and surrounding chrome quiet, then invest real craft and visual richness into **1–2 domain-authentic focal pieces** (a tactile product object, carefully encoded chart, architectural/editorial visual, or real photography).

- **Avoid BOTH Waves of AI Slop**: Do not trade Phase-1 slop (purple gradients, glow orbs, glass pills) for **AI Slop 2.0 ("Claude-core")** — warm beige `#f5f4ed` + terracotta `#c44d24` + serif headline with one italicized colored word + monospace dot eyebrows + 3-column hero mini-facts strips + 3 miniature CSS toy cards inside a drafting-grid box.
- **Pick a Real Hero Visual Architecture**: On SaaS/fintech/devtool landing pages, use a decisive `#FFFFFF`, `#000000`/`#070709`, or full-bleed photographic ground paired with either (a) a **wide, high-density real software workspace bleeding off the bottom edge of the viewport**, (b) a bespoke studio hardware/editorial scene (generated with an image tool when available), (c) a live interactive utility, or (d) stark architectural space. Reserve warm paper + literary serif strictly for genuine publishing, hospitality, food, or heritage brands.
- **Use Domain-Native Conversion UI**: Prefer inline work-email capture for B2B/fintech, OS-aware download or CLI/prompt copy for devtools, or a live calculator where fitting—rather than reflexively pasting `[Start free →] [Watch demo]` + a 3-column mini-facts strip.

Read [human-craft-playbook.md](./references/human-craft-playbook.md) and choose **one** domain-authentic archetype (or anchor to the product's existing non-slop brand) before editing any code:
- **Editorial / Print** (publishing, writing, consumer culture, essays, portfolios)
- **Architectural Grid / Swiss** (fintech, developer infrastructure, enterprise tools, documentation)
- **Industrial / Spec-Sheet** (hardware, audio, scientific, dev-tools, precision utilities)
- **Quiet Craft / Restrained Utility** (productivity apps, workspaces, linear/issue trackers, personal sites)
- **Tactile Warm Human** (collaboration, indie products, community, hospitality, local business)
- **High-Contrast Showcase** (design studios, creative products, photography, physical goods)

Define an explicit mini design contract (in your plan or a CSS token block) before touching components:
- **Surface & Neutral Ramp**: Tinted OKLCH/hex neutrals (never pure `#000000` + `#ffffff` pairs or generic `#030712` + indigo). Define canvas, elevated surface, hairline border, primary ink, and muted ink with verified WCAG AA+ contrast.
- **Accent Discipline**: Max 1 primary brand accent (plus semantic error/warning/success only where data requires it). Zero decorative multi-hue gradients or floating blur orbs.
- **Typography System**: Specific font pairing matched to the domain (never bare `Inter`/`Roboto` everywhere, and never decorative serif on numeric KPIs). Set explicit display, heading, body, caption, and monospace roles.
- **Border Radius & Elevation Policy**: Pick a restrained geometric scale matched to the brand (`6px` controls / `8–10px` outer containers for warm/product UIs, `2–4px` for utilitarian tools, or `0px` only for deliberately Swiss/industrial/brutalist sites — never puffy `16–28px` boxes everywhere or floating `999px` pill navbars/CTAs) and apply concentric math (`R_outer = R_inner + padding`) on nested elements.
- **Pacing Plan**: Map out how each section's layout *changes* rhythm to fit its content (e.g., left-aligned editorial intro -> exposed hairline rail split -> dense specification table -> single unboxed column) instead of repeating boxed grids.

### Phase 4: Systematic Humanization Refactor

Refactor the codebase cleanly across all 7 layers:

1. **Architecture & Pacing**: Break the SaaS conveyor belt. Remove redundant sections, unbox content that does not need a card container, vary column ratios and density (dense information blocks alternating with real negative space), and consider left-aligned or typographic openings instead of centered hero stacks.
2. **Color, Surfaces & Tactile Materiality**: Strip `from-indigo-*`/`via-purple-*`/`to-cyan-*` gradients, `bg-clip-text` gradient headlines, `blur-3xl` glow blobs, neon card halos, and `backdrop-blur` on content containers. Replace with tinted neutral steps, crisp `1px` hairlines (`rgba(0,0,0,0.08)` light / `rgba(255,255,255,0.08)` dark), subtle top-edge catch-lights on dark interactive controls (`inset 0 1px 0 rgba(255,255,255,0.1)`), and restrained layered shadows where elevation is meaningful.
3. **Typography & Optical Craft**:
   - Load deliberate fonts suited to the chosen archetype (prefer weights `400–600`; avoid heavy `800–900` shouty headings and wide-tracked `ALL CAPS` everywhere—use calm sentence case for interface labels).
   - Add `text-wrap: balance` to headings, `text-wrap: pretty` to body paragraphs, `max-w-[60ch–70ch]` reading measure, and `font-variant-numeric: tabular-nums` with consistent precision across sibling metrics (don't mix `$48,210` with `$124,860.40`).
   - Apply optical alignment (tighter tracking on large display text only, slight vertical nudge when pairing icons with caps, reduced padding on icon side of buttons).
   - Remove orphan single-word colored line breaks designed purely for "punchy" SaaS aesthetics.
4. **Icons, Focal Craft & Data**:
   - **Keep functional icons—upgrade their craft**: Never nuke useful navigation, toolbar, or action icons. Replace emoji chrome (`🏠`, `📥`, `💰`) and icons trapped inside tinted rounded squares (`p-2 rounded-lg bg-*-500/10`) with **one** unified line-icon family at one consistent size (`15–18px`) and stroke weight (`1.5px`), colored in muted/secondary text ink and locked to a fixed-width column so text aligns cleanly. Delete only filler icons (e.g., decorative icons repeated on every card title or bullet).
   - **Build 1–2 focal craft pieces**: Instead of flattening the whole page into empty boxes, give the product's core subject real material presence—e.g., a tactile physical object built cleanly in code (payment card, device frame, receipt), a richly encoded multi-series visualization, bespoke linework, or real photography—while keeping chrome calm around it.
   - Delete macOS 3-dot (`● ● ●`) fake browser frames, card-in-card nesting, and thick left/right colored accent stripes (`border-l-4`).
   - Fix dashboards: vary card proportions (hero focal visualization vs compact stat cards), keep numbers internally consistent and realistic (not all `+14%` green), remove copied sparklines and legendless colored dots, ensure charts render at full width with aligned axes.
5. **Copywriting & Entities**:
   - Replace AI buzzwords (*Supercharge, Seamless, Unlock, Elevate, Transform, Empower, Simple transparent pricing, Built for modern teams, At a glance, Say goodbye to*) with plain, concrete statements of what the product does and who it is for.
   - Cut em-dash (`—`) spam by 80%+. Rewrite `"It's not X, it's Y"` tropes.
   - Purge AI cliché names/brands (*Maya Lindqvist, Okafor, Sophia Martinez, Meridian, Vertex, Nimbus, Strata, Cortex, Orbital, Quanta, Northwind, Verdant, Lumina, Aether, Canopy/Bloom/Thrive*) and unverified fake social proof (`Trusted by 12K+ teams`). Use grounded domain examples or remove fake testimonials/logo bars altogether.
   - Eliminate duplicated header + hero CTAs and literal template-name H1s.
6. **Motion & Micro-Interactions**:
   - Remove `initial={{ opacity: 0 }}` / `whileInView` reveal animations on primary content so nothing ever traps invisible or loads washed out. Above-the-fold content must render at `opacity: 1` immediately.
   - Replace bouncy elastic curves and `hover:scale-105` card zooms with crisp `140ms–220ms` ease-out color/border/opacity transitions or restrained spring physics.
   - Respect `prefers-reduced-motion`.
7. **Functional & Edge-State Polish**:
   - Wire up or remove dead `href="#"` links and inert buttons.
   - Fix desktop vs mobile navigation breakpoints (never show a mobile hamburger at `>= 1024px`).
   - Add proper `type` / `inputmode`, explicit `<label>` bindings, inline validation, and preserved state on form errors.
   - Add honest loading, empty, and error states (and remove fake skeleton timers on static demo data).
   - Strip builder watermarks (`Edit with Lovable`, `Built with Bolt`, etc.).

### Phase 5: Re-Audit & Live DOM Verification

1. Re-run the mechanical v3 static scanner:
   ```bash
   python scripts/scan_vibe_slop.py <project-root>
   ```
   Resolve every remaining high/medium finding (or justify genuine false positives).
2. Run the live browser DOM audit script in [dom-audit-checklist.md](./references/dom-audit-checklist.md) at **`1920×1080`**, **`1280×800`**, and **`390×844`** (when runnable). Fix every reported defect before handing off:
   - **Zero abrupt bottom cutoffs or hollow stretched containers**: Never leave a blank strip below a standalone hero on `1920×1080`, and never blindly stretch an app frame so it creates `>120px` of hollow white emptiness inside. Give every page deliberate visual closure (either a soft bottom preview veil + grounded quiet footer/colophon strip, or complete multi-section flow).
   - **True optical vertical centering on every control**: Zero top-pinned or wrapped text inside fixed-height buttons, tabs, pills, or badges (`display: inline-flex; align-items: center; justify-content: center; line-height: 1; white-space: nowrap;`).
   - **Zero horizontal table clipping or cascade bugs**: Place `@media (max-width: ...)` overrides *after* base rules; ensure tables fit mobile viewports cleanly without clipping primary numeric columns.
   - **Anti-Wireframe Check**: Verify tactile depth (bevel/top catch-lights, surface steps), at least 1–2 memorable focal pieces, confident type scale, and WCAG AA+ contrast (`>= 4.5:1` small text).
3. Run the project's build/lint/typecheck command to ensure zero regressions.

### Phase 6: Concise Handoff Summary

Report:
- Chosen human art direction & token summary (palette, fonts, geometry).
- Top vibe-coded tells detected and removed (with file references).
- Verification results (scanner hit delta, build status, visual check).
