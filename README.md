<div align="center">

<h1>devibe</h1>

<p>
  <strong>Turn vibe-coded AI frontends into serious, credible, human-crafted software.</strong>
</p>

<p>
  An agent skill + deterministic 35-rule static scanner + live DOM craft audit for
  <strong>Google Antigravity</strong>, <strong>Claude Code</strong>, <strong>Codex</strong>, and <strong>Cursor</strong>.
</p>

<p>
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-111111?style=flat-square" />
  <img alt="Static Scanner: 35+ Rules" src="https://img.shields.io/badge/scanner-35%2B%20rules-111111?style=flat-square" />
  <img alt="Dependencies: Zero" src="https://img.shields.io/badge/dependencies-zero-111111?style=flat-square" />
  <img alt="Catches Wave 1 + Claude-core" src="https://img.shields.io/badge/catches-Wave%201%20%2B%20Claude--core-2563eb?style=flat-square" />
</p>

</div>

---

## Before & After

> **`devibe` doesn't just strip purple gradients — it stops agents from snapping straight into "AI Slop 2.0" (warm beige + terracotta + italic serif + fake widgets) and builds interfaces that look like real product & engineering teams shipped them.**

### 1. Wave-1 Neon SaaS Hero → Serious Infrastructure Site (`examples/cloud-hero-*.html`)

<table>
  <thead>
    <tr>
      <th width="50%">Before — Wave-1 Neon Vibe-Coded Slop (<code>36</code> scanner hits)</th>
      <th width="50%">After — <code>/devibe</code> (<code>0</code> scanner hits)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><img src="assets/cloud-hero-before.png" alt="Vibe-coded purple gradient cloud monitoring hero with emoji nav and fake 25,000+ stars" /></td>
      <td><img src="assets/cloud-hero-after.png" alt="Devibed obsidian infrastructure hero with CLI install bar and 3-pane eBPF trace console" /></td>
    </tr>
    <tr>
      <td>Purple radial glows, glass pill nav, emoji links, pulsing badge, <code>72px</code> gradient H1, fake 5-star proof, 3-card emoji grid.</td>
      <td>Stepped obsidian ground, slim changelog bar, upright <code>Geist 500</code> H1, devtool-native CLI copy strip, 3-pane trace + latency spike + span waterfall console, grounded SOC 2 footer.</td>
    </tr>
  </tbody>
</table>

### 2. Wave-2 "Claude-Core" Dashboard → Credible Operations Workspace (`examples/ops-dashboard-*.html`)

<table>
  <thead>
    <tr>
      <th width="50%">Before — Wave-2 "Claude-Core" Slop (<code>35</code> scanner hits)</th>
      <th width="50%">After — <code>/devibe</code> (<code>0</code> scanner hits)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><img src="assets/ops-dashboard-before.png" alt="Claude-core warm beige and terracotta dashboard with Instrument Serif KPIs, macOS dots, and Maya Lindqvist fake feed" /></td>
      <td><img src="assets/ops-dashboard-after.png" alt="Devibed daylight operations dashboard with aligned stroke icons, realistic deltas, and settled volume chart" /></td>
    </tr>
    <tr>
      <td>Warm beige + terracotta grid, macOS 3-dot frame, <code>// KEY METRICS //</code>, <code>Instrument Serif</code> KPIs, all-green <code>🔥 +12.1%!!</code> (even on failed charges), <code>Maya Lindqvist</code> / <code>Meridian</code> fake pool.</td>
      <td>Crisp daylight architectural workspace, uniform <code>15px</code> stroke icons, realistic mixed deltas (<code>+4 in retry queue</code>), scaled <code>$0–$30k</code> settled volume chart, grounded settlement ledger.</td>
    </tr>
  </tbody>
</table>

---

## Why `devibe`?

Most "anti-slop" prompts fail in two predictable ways:

1. **The Wave-2 "Claude-core" Trap:** Ban purple gradients and LLMs immediately snap to the *next* AI monoculture — warm beige (`#f6f4ef`), burnt terracotta (`#c44d24`), an editorial serif headline with *one italicized colored word*, monospace dot eyebrows, `Instrument Serif` KPIs, and miniature CSS toy cards inside a drafting grid.
2. **Sterile Wireframes & Layout Bugs:** Stripping effects blindly leaves dead flat boxes, abrupt bottom cutoffs on `1920×1080` monitors, top-pinned button text (`height: 28px` without `inline-flex`), `@media` cascade bugs, and clipped mobile tables.

`devibe` was built from a live visual audit of **34+ websites** — comparing real vibe-coded apps (`v0`, `Lovable`, `Bolt`) against real category-leading human sites (`Stripe`, `Linear`, `Ramp`, `Brex`, `Attio`, `Mercury`, `Clerk`, `Vercel`, `Raycast`, `Wise`, `Resend`, `Framer`, `Teenage Engineering`, `Rauno Freiberg`, `U.S. Graphics`, `Craig Mod`, `Are.na`).

---

## What's Inside

```text
devibe/
├── plugin.json                        # Google Antigravity plugin manifest (auto-loads skill + always-on rule)
├── rules/AGENTS.md                    # Always-on Auto-Devibe rule (prevents slop automatically on every UI task)
├── .claude-plugin/                    # Claude Code plugin & marketplace manifests
├── .cursor/rules/devibe.mdc           # Cursor auto-attach rule for *.html, *.css, *.tsx, *.jsx, *.vue, *.svelte
└── skills/devibe/
    ├── SKILL.md                       # Proactive 6-phase audit -> art direction -> refactor -> verify runbook
    ├── references/
    │   ├── slop-catalog.md            # Wave-1 neon slop + Wave-2 Claude-core + fake entity & UX catalog
    │   ├── human-craft-playbook.md    # 6 domain archetypes + 4 hero architectures + optical/CSS craft rules
    │   └── dom-audit-checklist.md     # Live browser JS audit (1920×1080, 1280×800, 390×844)
    └── scripts/
        └── scan_vibe_slop.py          # Zero-dependency Python 3 static scanner (35+ rules)
```

### Static Scanner (`scan_vibe_slop.py`)

Runs with zero dependencies (`Python 3` stdlib only) across `.tsx`, `.jsx`, `.html`, `.vue`, `.svelte`, `.css`, `.scss`, `.ts`, and `.js`:

```bash
python skills/devibe/scripts/scan_vibe_slop.py ./your-project
```

```text
Scanned 1 files in examples/ops-dashboard-before.html
Findings: 14 high, 16 medium, 5 low (35 total)
------------------------------------------------------------------------
[HIGH  ] ops-dashboard-before.html:66 (chrome/macos-traffic-lights)
[HIGH  ] ops-dashboard-before.html:72 (copy/ai-buzzword-copy)
[HIGH  ] ops-dashboard-before.html:105 (copy/ai-fake-name-pool)
[MEDIUM] ops-dashboard-before.html:1 (color/claude-core-palette)
[MEDIUM] ops-dashboard-before.html:71 (typography/italic-accent-h1-cliche)
...
```

Catches both **Tailwind** and **raw CSS**:
- **Wave-1 slop:** purple/indigo gradients, `bg-clip-text` gradient text, `blur-3xl` glow orbs, neon shadows, glassmorphism cards, `>=16px` bubble corners, `999px` pill navbars, emoji chrome, macOS 3-dot frames, `transition-all`, bouncy `hover:scale-110`, `opacity: 0` scroll traps.
- **Wave-2 "Claude-core" slop:** warm-beige + terracotta SaaS combos, single italicized `<em>` accent word inside `<h1>`, drafting-grid boxes, `animate-pulse` badges, fake `10,000+` star rows, recycled AI fake-name pools (`Maya Lindqvist`, `Daniel Okafor`, `Sophia Martinez`, `Meridian`, `Vertex`, `Nimbus`).
- **Mechanical craft bugs:** fixed-height controls missing `inline-flex` centering, `@media (max-width)` cascade overrides, unloaded webfonts, mixed currency precision (`$94,280.50` vs `$4,200`), missing `tabular-nums`, dead `href="#"` links, off-grid arbitrary pixel spacing.

### Live DOM Craft Audit (`dom-audit-checklist.md`)

An executable browser snippet checked across **`1920×1080`**, **`1280×800`**, and **`390×844`** to mechanically verify:
- Zero horizontal page overflow or clipped mobile table columns
- Zero abrupt bottom gaps on `1080p` monitors or `>120px` hollow stretched containers
- Zero off-center or accidentally wrapped control text (`topGap` vs `botGap` check)
- Zero `opacity: 0` traps, broken `<img>` tags, or non-concentric nested border radii

---

## Install (Automatic Mode — Every Website Non-Slop By Default)

`devibe` ships with both a **proactive `SKILL.md` description** (so agents automatically activate it on any frontend task) AND native **always-on / file-glob rules** for automatic enforcement without typing `/devibe`.

### Google Antigravity (Recommended: Plugin Install -> Auto-Enforced Globally)

Installing the full repo into `~/.gemini/config/plugins/devibe` activates both the `/devibe` skill **and** `rules/AGENTS.md` (`trigger: always_on`) across every workspace automatically:

```bash
mkdir -p ~/.gemini/config/plugins
git clone https://github.com/Nikolas1201/devibe.git ~/.gemini/config/plugins/devibe
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.gemini\config\plugins" | Out-Null
git clone https://github.com/Nikolas1201/devibe.git "$HOME\.gemini\config\plugins\devibe"
```

> Prefer manual skill-only install? Copy only `skills/devibe` into `~/.gemini/config/skills/devibe` (or `.agents/skills/devibe` per project).

### Claude Code

```bash
claude plugin install devibe --marketplace Nikolas1201/devibe
```

*(Optional: copy `rules/AGENTS.md` into your `~/.claude/CLAUDE.md` or project `CLAUDE.md` to enforce it unconditionally in addition to proactive skill matching.)*

### Cursor

Copy the skill and the glob-triggered `.cursor/rules/devibe.mdc` rule into your project (auto-attaches on `*.html`, `*.css`, `*.scss`, `*.jsx`, `*.tsx`, `*.vue`, `*.svelte`, `*.astro`):

```bash
git clone https://github.com/Nikolas1201/devibe.git /tmp/devibe
mkdir -p .agents/skills .cursor/rules
cp -r /tmp/devibe/skills/devibe .agents/skills/
cp /tmp/devibe/.cursor/rules/devibe.mdc .cursor/rules/
```

### Codex / Cross-Agent

```bash
git clone https://github.com/Nikolas1201/devibe.git /tmp/devibe
mkdir -p ~/.agents/skills && cp -r /tmp/devibe/skills/devibe ~/.agents/skills/
```

*(Append `rules/AGENTS.md` to your `AGENTS.md` to make it unconditionally active on every project.)*

---

## Usage

Invoke the skill directly or ask in plain English:

```text
/devibe
/devibe audit and rebuild src/app/page.tsx so it looks human-made
/devibe fix the AI slop on this dashboard and check it at 1920x1080 and mobile
```

### The 6-Phase Workflow

| Phase | What the agent does |
| :--- | :--- |
| **1. Mechanical & Manual Audit** | Runs `scan_vibe_slop.py` + audits structure, hero formula, copy, and fake data against `slop-catalog.md`. |
| **2. Live Visual Inspection** | Checks desktop (`1920×1080`, `1280×800`) and mobile (`390×844`) for contrast, overflow, and `opacity: 0` voids. |
| **3. Triage & Art Direction** | Preserves real brand DNA, picks 1 of 6 domain archetypes + 1 of 4 proven hero architectures, and locks tokens. |
| **4. 7-Layer Refactor** | Rebuilds pacing, tinted neutrals, typography, unified line icons + 1–2 focal craft pieces, human copy, motion, and states. |
| **5. Re-Scan & Live DOM Audit** | Re-runs `scan_vibe_slop.py` (target: `0` high/medium) + executes `dom-audit-checklist.md` across 3 viewports. |
| **6. Concise Handoff** | Summarizes chosen art direction, exact tells removed, and verification results. |

---

## License

[MIT](LICENSE) — free to use, modify, and ship in personal or commercial projects.
