#!/usr/bin/env python3
"""
Static scanner (v3) for vibe-coded / AI-generated ("AI slop") UI patterns,
Wave-2 "Claude-core" tells, raw-CSS slop, and mechanical layout/craft bugs.
Zero external dependencies (Python 3 stdlib only).

Usage:
    python scan_vibe_slop.py <project_root_or_file> [--json]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

SCAN_EXTENSIONS = {
    ".tsx", ".jsx", ".ts", ".js", ".mjs", ".cjs",
    ".html", ".htm", ".vue", ".svelte", ".astro",
    ".css", ".scss", ".sass", ".less",
}

IGNORE_DIRS = {
    "node_modules", ".git", ".next", ".nuxt", ".svelte-kit",
    "dist", "build", "out", ".vercel", ".turbo", "coverage",
    "__pycache__", ".venv", "venv", "vendor",
}


@dataclass(frozen=True)
class Rule:
    id: str
    severity: str  # high | medium | low
    category: str
    pattern: re.Pattern[str]
    message: str
    fix: str


@dataclass
class Finding:
    file: str
    line: int
    rule_id: str
    severity: str
    category: str
    match: str
    message: str
    fix: str


RULES: list[Rule] = [
    # --- Color, Gradients & Glows (Tailwind + Raw CSS) ---
    Rule(
        id="purple-indigo-gradient",
        severity="high",
        category="color",
        pattern=re.compile(
            r"(?:from|via|to)-(?:indigo|purple|violet|fuchsia)-[3-7]00[^\n\"'`]*?(?:from|via|to)-(?:purple|violet|cyan|blue|pink|fuchsia)-[3-7]00"
            r"|linear-gradient\([^)]*(?:#(?:8b5cf6|a855f7|6366f1|7c3aed|5b34b8|c084fc|f0abfc|818cf8)|purple|violet)",
            re.IGNORECASE,
        ),
        message="Cliché purple/indigo/violet AI gradient.",
        fix="Replace with solid tinted neutral surfaces and at most 1 disciplined brand accent.",
    ),
    Rule(
        id="gradient-text",
        severity="high",
        category="color",
        pattern=re.compile(r"bg-clip-text\s+text-transparent|background-clip\s*:\s*text", re.IGNORECASE),
        message="Gradient text heading (strong Phase-1 AI slop tell).",
        fix="Use crisp high-contrast solid ink (or deliberate 2-tone ink contrast).",
    ),
    Rule(
        id="floating-glow-orb",
        severity="high",
        category="color",
        pattern=re.compile(
            r"blur-(?:2xl|3xl|\[[4-9]\dpx\]|\[1\d\dpx\])"
            r"|radial-gradient\([^)]*rgba\(\s*(?:139|168|124|167|99|236)\s*,",
            re.IGNORECASE,
        ),
        message="Large blurred ambient glow orb or neon radial color wash.",
        fix="Delete decorative glow blobs; create hierarchy with stepped neutral surfaces or 1px hairlines.",
    ),
    Rule(
        id="colored-neon-shadow",
        severity="high",
        category="color",
        pattern=re.compile(
            r"(?:box-shadow|drop-shadow|shadow-\[)[^\n;]*rgba\(\s*(?:139|168|124|167|99|59)\s*,\s*(?:58|85|92|102|130|139)\s*,\s*(?:237|246|247|241|250)",
            re.IGNORECASE,
        ),
        message="Colored purple/blue neon glow shadow.",
        fix="Use subtle neutral shadows on light themes or stepped surfaces + 1px hairlines on dark themes.",
    ),
    Rule(
        id="glassmorphism-overuse",
        severity="medium",
        category="surface",
        pattern=re.compile(r"backdrop-blur-(?:sm|md|lg|xl|2xl)|backdrop-filter\s*:\s*blur\(", re.IGNORECASE),
        message="Glassmorphism backdrop blur detected (verify it is strictly on a floating overlay, not content cards/badges).",
        fix="Use solid stepped surfaces + 1px hairlines for cards, navbars, and content containers.",
    ),
    Rule(
        id="side-tab-border",
        severity="medium",
        category="surface",
        pattern=re.compile(r"border-[lr]-[48]\b|border-(?:left|right)\s*:\s*[4-8]px\s+solid", re.IGNORECASE),
        message="Thick side-tab accent border on card/callout.",
        fix="Use a clean 1px perimeter hairline or unbordered typographic callout.",
    ),
    Rule(
        id="over-rounded-bubble-ui",
        severity="medium",
        category="surface",
        pattern=re.compile(
            r"\brounded-(?:2xl|3xl)\b|border-radius\s*:\s*(?:1[6-9]|2\d|3\d)px|--radius(?:-lg)?\s*:\s*(?:1[6-9]|2\d|3\d)px",
            re.IGNORECASE,
        ),
        message="Over-rounded corner radius (>=16px) — common 'bubble-wrap' vibe-coded UI tell.",
        fix="Tighten to restrained concentric 4px-10px radii (or 0-4px for Swiss/industrial).",
    ),
    Rule(
        id="pill-navbar-or-cta",
        severity="medium",
        category="surface",
        pattern=re.compile(
            r"<(?:nav|header|button)\b[^>]*\brounded-full\b"
            r"|\.(?:btn|button|toast|nav|header)\b[^}]*border-radius\s*:\s*999(?:9)?px",
            re.IGNORECASE,
        ),
        message="Floating pill navbar, toast, or pill-everything CTA button (overused AI/shadcn default).",
        fix="Use restrained 4px-8px corners; reserve 999px/50% for avatars and tiny status dots.",
    ),
    Rule(
        id="drafting-grid-box",
        severity="low",
        category="surface",
        pattern=re.compile(r"background-size\s*:\s*(?:32|40|48|64)px\s+(?:32|40|48|64)px", re.IGNORECASE),
        message="Decorative CSS grid-line background pattern (common AI hero/widget box tell).",
        fix="Use a clean solid/fluted architectural ground or real product canvas.",
    ),

    # --- Icons, Badges & Chrome Clichés ---
    Rule(
        id="sparkle-emoji-slop",
        severity="high",
        category="chrome",
        pattern=re.compile(r"[✨🚀⚡💡🔥🎯🌟💸💳👋😬🏠📥👥📊🏢💼🌱🎁🔔🔍]"),
        message="Emoji used as UI chrome, icon, or decoration.",
        fix="Replace functional nav/action emojis with one unified 15-18px 1.5px-stroke line icon set; delete decorative ones.",
    ),
    Rule(
        id="sparkles-lucide-icon",
        severity="medium",
        category="chrome",
        pattern=re.compile(r"<(?:Sparkles|Wand2|Rocket)\b"),
        message="Sparkles/Wand2/Rocket decorative icon (common AI pill/badge cliché).",
        fix="Remove unless directly triggering a real generative action.",
    ),
    Rule(
        id="icon-in-tinted-box",
        severity="medium",
        category="chrome",
        pattern=re.compile(
            r"(?:w|h)-(?:10|12)\s+(?:h|w)-(?:10|12)[^\n\"'`]*?rounded-(?:lg|xl|2xl)[^\n\"'`]*?bg-[a-z]+-(?:500|600|400)/(?:10|15|20)",
            re.IGNORECASE,
        ),
        message="Icon-in-tinted-rounded-square badge (classic 3-card AI feature grid pattern).",
        fix="Remove decorative icon tiles; keep clean unboxed 1.5px line icons only where they aid wayfinding.",
    ),
    Rule(
        id="macos-traffic-lights",
        severity="high",
        category="chrome",
        pattern=re.compile(r"bg-red-[45]00[^\n]{0,160}bg-(?:yellow|amber)-[45]00[^\n]{0,160}bg-green-[45]00", re.IGNORECASE),
        message="Fake macOS 3-dot traffic light window header.",
        fix="Remove fake OS window chrome; frame real UI with a crisp 1px hairline.",
    ),
    Rule(
        id="slash-section-label",
        severity="medium",
        category="chrome",
        pattern=re.compile(r"//\s*[A-Z][A-Za-z\s]{2,28}\s*//"),
        message="Decorative '// Section //' slash-wrapped label.",
        fix="Replace with a clean typographic heading or restrained metadata label.",
    ),
    Rule(
        id="builder-watermark",
        severity="high",
        category="chrome",
        pattern=re.compile(r"Edit with\s+(?:♥\s*)?Lovable|Built with\s+(?:Bolt|v0)|Made with\s+(?:Lovable|Bolt|v0)", re.IGNORECASE),
        message="AI builder platform watermark still present.",
        fix="Remove platform watermark badge completely.",
    ),

    # --- Typography & Motion ---
    Rule(
        id="transition-all-catchall",
        severity="medium",
        category="motion",
        pattern=re.compile(r"\btransition-all\b|transition\s*:\s*all\b", re.IGNORECASE),
        message="Catch-all transition-all animates unintended layout properties and causes jank.",
        fix="Transition explicit properties only (color, background, border-color, opacity, transform).",
    ),
    Rule(
        id="bouncy-hover-scale",
        severity="medium",
        category="motion",
        pattern=re.compile(r"hover:scale-(?:105|110|125)\b|cubic-bezier\(\s*[^,]+,\s*1\.[2-9]", re.IGNORECASE),
        message="Bouncy overshoot spring or aggressive hover scale zoom.",
        fix="Use subtle 140-200ms ease-out color/border/opacity transitions (tiny 0.98 press scale only).",
    ),
    Rule(
        id="scroll-reveal-opacity-trap",
        severity="high",
        category="motion",
        pattern=re.compile(
            r"initial=\{\{[^}]*opacity\s*:\s*0[^}]*\}\}[^\n]{0,200}whileInView"
            r"|\.(?:reveal|fade-up|animate-on-scroll)\s*\{[^}]*opacity\s*:\s*0",
            re.IGNORECASE,
        ),
        message="Scroll-reveal opacity:0 trap (frequently leaves sections invisible or washed out).",
        fix="Render primary content visible immediately at opacity: 1.",
    ),
    Rule(
        id="pulsing-badge-slop",
        severity="high",
        category="motion",
        pattern=re.compile(r"\banimate-(?:pulse|ping|bounce)\b|@keyframes\s+(?:float|bob)\b", re.IGNORECASE),
        message="Looping pulse/ping/bounce/float animation on decorative UI chrome.",
        fix="Remove decorative looping animations; keep chrome grounded and static.",
    ),
    Rule(
        id="shouty-heavy-heading",
        severity="low",
        category="typography",
        pattern=re.compile(r"<h[12]\b[^>]*\bfont-(?:extrabold|black)\b|h[12]\b[^{]*\{[^}]*font-weight\s*:\s*(?:800|900)", re.IGNORECASE),
        message="Heavy 800/900 heading weight (common AI template tell; human craft prefers 400-600 + size).",
        fix="Use weight 400-600 and clear size/contrast hierarchy unless deliberately brutalist.",
    ),
    Rule(
        id="italic-accent-h1-cliche",
        severity="medium",
        category="typography",
        pattern=re.compile(r"<h1\b[^>]*>[^<]*<em>[^<]+</em>", re.IGNORECASE),
        message="Single italicized word inside H1 (signature 2025-2026 'Claude-core' AI slop cliché).",
        fix="Set the headline in clean upright type without a single-word italic accent trick.",
    ),
    Rule(
        id="wide-tracked-uppercase-label",
        severity="low",
        category="typography",
        pattern=re.compile(r"tracking-\[0\.(?:1[4-9]|2\d)em\]|letter-spacing\s*:\s*0?\.(?:1[6-9]|2\d)em", re.IGNORECASE),
        message="Overly wide-tracked uppercase label style.",
        fix="Prefer calm sentence-case interface labels with natural tracking.",
    ),
    Rule(
        id="overused-default-font",
        severity="low",
        category="typography",
        pattern=re.compile(r"font-family\s*:\s*['\"]?(?:Inter|Roboto|Plus Jakarta Sans|Space Grotesk)\b", re.IGNORECASE),
        message="Overused AI default typeface detected (verify intentional pairing/domain fit).",
        fix="Choose a domain-appropriate typeface with deliberate voice and optical sizing.",
    ),

    # --- Copywriting & Fake Entity Tells ---
    Rule(
        id="ai-buzzword-copy",
        severity="high",
        category="copy",
        pattern=re.compile(
            r"\b(?:Supercharge your|Seamless(?:ly)?\s+(?:integrat|workflow|experience|automate)|Unlock\s+(?:the\s+power|your|actionable)|"
            r"Elevate your|Simple,\s*transparent pricing|Built for modern teams|Say goodbye to|"
            r"at a glance|Revolutionize your|Next-generation\s+(?:platform|workflow|analytics)|"
            r"Empower(?:ing)?\s+(?:your\s+)?teams|Everything you need to\s+(?:build|scale|grow|succeed)|"
            r"10x faster|all-in-one AI-powered)\b",
            re.IGNORECASE,
        ),
        message="Cliché AI SaaS marketing phrase.",
        fix="Rewrite in plain, concrete human language naming specific capabilities.",
    ),
    Rule(
        id="greeting-headline",
        severity="medium",
        category="copy",
        pattern=re.compile(r"<h[12]\b[^>]*>[^<]*Welcome back,\s*[A-Z]", re.IGNORECASE),
        message="Cliché dashboard greeting headline ('Welcome back, Name!').",
        fix="Use the concrete page or period title (e.g., 'Overview' or 'October 2026').",
    ),
    Rule(
        id="shouty-exclamation-ui",
        severity="medium",
        category="copy",
        pattern=re.compile(r"!!|>[^<]{2,60}!\s*</(?:p|span|button|a|h[1-6])>", re.IGNORECASE),
        message="Exclamation mark(s) in UI chrome, metrics, or headings.",
        fix="Remove exclamation marks from interface copy; use calm, factual statements.",
    ),
    Rule(
        id="fake-social-proof-stars",
        severity="high",
        category="copy",
        pattern=re.compile(r"⭐{3,}|(?:Loved|Trusted)\s+by\s+\d[\d,]*\+?\s+(?:teams|businesses|companies|users)", re.IGNORECASE),
        message="Unverified template social proof ('Loved by 10,000+ teams' / star emoji row).",
        fix="Remove unverified claims or replace with verifiable product evidence.",
    ),
    Rule(
        id="ai-fake-name-pool",
        severity="high",
        category="copy",
        pattern=re.compile(
            r"\b(?:Maya Lindqvist|Aisha Okafor|Daniel Okafor|Sophia Martinez|Elena Vance|Marcus Vance|"
            r"Priya Raman|Sarah Jenkins|Alex Rivera|Quanta Labs|Northwind Analytics|Verdant Health|"
            r"Cobalt Robotics|Ferrostack|Fernleaf Goods)\b",
            re.IGNORECASE,
        ),
        message="Recycled AI fake person/company name.",
        fix="Replace with grounded domain examples or real customer data.",
    ),
    Rule(
        id="ai-fake-brand-cluster",
        severity="medium",
        category="copy",
        pattern=re.compile(
            r"\b(?:Meridian|Vertex|Voltaic|Nimbus|Strata|Cortex|Orbital|Lumina|Aether|Zenith)\b",
            re.IGNORECASE,
        ),
        message="Likely AI-generated placeholder brand name (verify if real).",
        fix="Replace fake entities with realistic domain names or remove the logo bar.",
    ),
    Rule(
        id="micro-reassurance-cliche",
        severity="medium",
        category="copy",
        pattern=re.compile(r"No credit card required|No sign-?up\.\s*No credit card", re.IGNORECASE),
        message="Template hero micro-reassurance cliché.",
        fix="Remove anxious SaaS filler unless specifically needed at checkout.",
    ),
    Rule(
        id="poetic-footer-sparkle",
        severity="low",
        category="copy",
        pattern=re.compile(r"Made with\s+[^<]{2,30}[✦♥❤️]", re.IGNORECASE),
        message="Cliché poetic AI footer sign-off ('Made with ... ✦').",
        fix="Use a plain colophon with real location, copyright, or contact details.",
    ),
    Rule(
        id="em-dash-headline-spam",
        severity="low",
        category="copy",
        pattern=re.compile(r"—[^<\n]{3,50}—"),
        message="Multiple em-dashes in a single line (common LLM cadence tell).",
        fix="Rewrite into crisp, direct sentences without chained em-dashes.",
    ),

    # --- Engineering, Layout & Alignment Bugs ---
    Rule(
        id="dead-hash-link",
        severity="medium",
        category="engineering",
        pattern=re.compile(r"""href=["']#["']"""),
        message="Dead placeholder href='#' link.",
        fix="Wire to a real route/anchor or use semantic <button type='button'>.",
    ),
    Rule(
        id="empty-click-handler",
        severity="medium",
        category="engineering",
        pattern=re.compile(r"onClick=\{\(\)\s*=>\s*\{\s*\}\}"),
        message="Inert empty onClick handler.",
        fix="Implement the real interaction or remove the fake control.",
    ),
    Rule(
        id="external-favicon-hotlink",
        severity="medium",
        category="engineering",
        pattern=re.compile(r"https?://(?:www\.)?(?:notion\.so|dropbox\.com|stripe\.com|shopify\.com)/favicon\.ico", re.IGNORECASE),
        message="Fragile third-party favicon hotlink (often breaks or mismatches fictional brands).",
        fix="Use local owned assets or clean typographic labels.",
    ),
    Rule(
        id="arbitrary-drunk-spacing",
        severity="low",
        category="layout",
        pattern=re.compile(r"\b(?:mt|mb|ml|mr|pt|pb|pl|pr|px|py|gap|h|w)-\[(?:5|7|9|11|13|17|19|21|22|23|26|27|31|34|38|41|42|46|58)px\]"),
        message="Odd off-grid arbitrary pixel spacing/height (signals uneven AI spacing).",
        fix="Snap spacing and control heights onto a consistent 4px rhythm (8, 12, 16, 20, 24, 32, 36...).",
    ),
]


def iter_files(root: Path):
    if root.is_file():
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
        for fname in filenames:
            p = Path(dirpath) / fname
            if p.suffix.lower() in SCAN_EXTENSIONS:
                yield p


def check_css_blocks(text: str, rel: str, findings: list[Finding]) -> None:
    """Whole-file structural CSS/HTML craft checks beyond single-line regex."""
    # 1. AI Slop 2.0 "Claude-core" warm-beige + terracotta palette combo
    beige_m = re.search(r"#(?:f5f4ed|f6f4ef|faf7f2|f7f4ee|f4f0e8|f5f2eb)\b", text, re.IGNORECASE)
    terra_m = re.search(r"#(?:c44d24|c96442|d97742|b85c38|c85527|cc5d35)\b", text, re.IGNORECASE)
    if beige_m and terra_m:
        findings.append(
            Finding(
                file=rel,
                line=1,
                rule_id="claude-core-palette",
                severity="medium",
                category="color",
                match=f"{beige_m.group(0)} + {terra_m.group(0)}",
                message="Warm beige + terracotta palette combo (AI Slop 2.0 'Claude-core' tell on SaaS/tech sites).",
                fix="Use crisp #ffffff, deep #000/#09090b, or photography for SaaS/fintech/devtools; keep warm paper strictly for genuine print/hospitality.",
            )
        )

    # 2. Fixed-height button/badge CSS rule missing flex/inline-flex vertical centering
    for m in re.finditer(r"(\.[a-z0-9_-]*(?:btn|button|badge|pill|chip|tag)[a-z0-9_-]*)\s*\{([^}]*)\}", text, re.IGNORECASE):
        sel, body = m.group(1), m.group(2)
        if re.search(r"\bheight\s*:\s*\d+px", body) and not re.search(r"display\s*:\s*(?:inline-)?(?:flex|grid)", body):
            lineno = text[: m.start()].count("\n") + 1
            findings.append(
                Finding(
                    file=rel,
                    line=lineno,
                    rule_id="uncentered-fixed-height-control",
                    severity="medium",
                    category="layout",
                    match=sel,
                    message=f"Fixed-height control '{sel}' lacks flex/grid vertical centering (risks top-pinned text).",
                    fix="Add 'display: inline-flex; align-items: center; justify-content: center; line-height: 1;'.",
                )
            )

    # 3. Mixed currency decimal formatting ($48,210 alongside $124,860.40)
    whole_curr = re.findall(r"[$€£]\d{1,3}(?:,\d{3})+(?!\.\d)", text)
    dec_curr = re.findall(r"[$€£]\d{1,3}(?:,\d{3})+\.\d{2}", text)
    if whole_curr and dec_curr:
        findings.append(
            Finding(
                file=rel,
                line=1,
                rule_id="mixed-currency-precision",
                severity="low",
                category="typography",
                match=f"{whole_curr[0]} vs {dec_curr[0]}",
                message="Mixed currency decimal formats across sibling figures.",
                fix="Use one consistent currency precision across sibling stats/tables.",
            )
        )

    # 4. Missing tabular-nums when file displays multiple formatted numbers
    if len(re.findall(r"[$€£]\d[\d,]*", text)) >= 3 and "tabular-nums" not in text:
        findings.append(
            Finding(
                file=rel,
                line=1,
                rule_id="missing-tabular-nums",
                severity="low",
                category="typography",
                match="currency figures without tabular-nums",
                message="Financial/metric figures found without 'font-variant-numeric: tabular-nums'.",
                fix="Apply 'font-variant-numeric: tabular-nums' (or Tailwind 'tabular-nums') to all metrics and tables.",
            )
        )

    # 5. Unloaded custom webfont referenced in CSS without Google Fonts link or @font-face
    if rel.endswith((".html", ".htm")):
        font_refs = re.findall(
            r'font-family\s*:\s*["\'](Cormorant Garamond|Playfair Display|Instrument Serif|Newsreader|DM Sans|Geist|IBM Plex Mono|Inter)["\']',
            text,
        )
        has_loader = ("fonts.googleapis.com" in text) or ("@font-face" in text) or ("fonts.bunny.net" in text)
        if font_refs and not has_loader:
            findings.append(
                Finding(
                    file=rel,
                    line=1,
                    rule_id="unloaded-webfont",
                    severity="medium",
                    category="typography",
                    match=", ".join(sorted(set(font_refs))),
                    message="Custom webfont named in CSS but never loaded via <link> or @font-face.",
                    fix="Load the declared font family or intentionally use a curated system stack.",
                )
            )

    # 6. Media query display:none overridden later in stylesheet by base selector
    for mq in re.finditer(r"@media\s*\([^)]*max-width[^)]*\)\s*\{([^{}]*\{[^}]*display\s*:\s*none[^}]*\}[^{}]*)\}", text, re.IGNORECASE):
        mq_end = mq.end()
        tail = text[mq_end:]
        for hidden_sel in re.findall(r"(\.[a-z0-9_-]+)\s*\{[^}]*display\s*:\s*none", mq.group(1), re.IGNORECASE):
            later = re.search(rf"(?<![\w-]){re.escape(hidden_sel)}\s*\{{[^}}]*display\s*:\s*(?:flex|grid|block)", tail, re.IGNORECASE)
            if later:
                lineno = text[: mq.start()].count("\n") + 1
                findings.append(
                    Finding(
                        file=rel,
                        line=lineno,
                        rule_id="media-query-cascade-bug",
                        severity="high",
                        category="layout",
                        match=f"@media {hidden_sel} overridden later",
                        message=f"Responsive '{hidden_sel} {{ display: none }}' is overridden by a later base declaration.",
                        fix="Place @media (max-width: ...) overrides AFTER the base selector rules.",
                    )
                )


def scan_file(path: Path, root: Path) -> list[Finding]:
    findings: list[Finding] = []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return findings

    rel = path.name if root.is_file() else str(path.relative_to(root)).replace("\\", "/")
    lines = text.splitlines()

    for lineno, line in enumerate(lines, start=1):
        if len(line) > 2000:
            continue
        for rule in RULES:
            m = rule.pattern.search(line)
            if m:
                snippet = m.group(0).strip()
                if len(snippet) > 80:
                    snippet = snippet[:77] + "..."
                findings.append(
                    Finding(
                        file=rel,
                        line=lineno,
                        rule_id=rule.id,
                        severity=rule.severity,
                        category=rule.category,
                        match=snippet,
                        message=rule.message,
                        fix=rule.fix,
                    )
                )

    # Multi-line macOS 3-dot traffic lights check
    if "bg-red-500" in text and "bg-green-500" in text and ("bg-yellow-500" in text or "bg-amber-500" in text):
        if not any(f.rule_id == "macos-traffic-lights" for f in findings):
            for idx, line in enumerate(lines, start=1):
                if "bg-red-500" in line:
                    window = "\n".join(lines[max(0, idx - 1) : min(len(lines), idx + 4)])
                    if ("bg-yellow-500" in window or "bg-amber-500" in window) and "bg-green-500" in window:
                        findings.append(
                            Finding(
                                file=rel,
                                line=idx,
                                rule_id="macos-traffic-lights",
                                severity="high",
                                category="chrome",
                                match="bg-red-500 + bg-yellow/amber-500 + bg-green-500",
                                message="Multi-line fake macOS 3-dot window header.",
                                fix="Remove fake OS window chrome; frame real UI with a crisp 1px hairline.",
                            )
                        )
                        break

    check_css_blocks(text, rel, findings)
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a web codebase for vibe-coded / AI slop UI patterns.")
    parser.add_argument("root", help="Project root directory or single file to scan")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(f"Error: path does not exist: {root}", file=sys.stderr)
        return 2

    all_findings: list[Finding] = []
    file_count = 0
    for fpath in iter_files(root):
        file_count += 1
        all_findings.extend(scan_file(fpath, root))

    sev_rank = {"high": 0, "medium": 1, "low": 2}
    all_findings.sort(key=lambda f: (sev_rank.get(f.severity, 9), f.file, f.line))

    counts = {
        "high": sum(1 for f in all_findings if f.severity == "high"),
        "medium": sum(1 for f in all_findings if f.severity == "medium"),
        "low": sum(1 for f in all_findings if f.severity == "low"),
    }

    if args.json:
        print(
            json.dumps(
                {
                    "root": str(root),
                    "files_scanned": file_count,
                    "summary": counts,
                    "findings": [asdict(f) for f in all_findings],
                },
                indent=2,
            )
        )
        return 0

    print(f"Scanned {file_count} files in {root}")
    print(f"Findings: {counts['high']} high, {counts['medium']} medium, {counts['low']} low ({len(all_findings)} total)")
    if not all_findings:
        print("Clean: no mechanical vibe-coded tells detected. Still run live DOM + visual audit.")
        return 0

    print("-" * 72)
    for f in all_findings:
        print(f"[{f.severity.upper():6}] {f.file}:{f.line} ({f.category}/{f.rule_id})")
        print(f"         Match: {f.match}")
        print(f"         Why:   {f.message}")
        print(f"         Fix:   {f.fix}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
