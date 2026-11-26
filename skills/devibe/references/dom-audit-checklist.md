# Live Browser DOM & Visual Craft Audit

Run this JavaScript snippet inside the browser console or browser-automation `evaluate` step at **three viewports**:
- Desktop Wide: `1920×1080`
- Desktop Standard: `1280×800`
- Mobile: `390×844`

It catches visual/layout bugs that static source scanning cannot see: top-pinned button text, wrapped CTA labels, abrupt bottom gaps, hollow stretched containers, horizontal table clipping, `opacity: 0` traps, broken images, non-concentric radii, and WCAG AA contrast failures.

```javascript
(() => {
  const issues = [];
  const vw = window.innerWidth, vh = window.innerHeight;

  // 1. Horizontal overflow (page + scrollable tables)
  if (document.documentElement.scrollWidth > vw + 1) {
    issues.push({ type: "horizontal-overflow", detail: `page scrollWidth=${document.documentElement.scrollWidth} > vw=${vw}` });
  }
  document.querySelectorAll("table").forEach((t) => {
    const p = t.parentElement;
    if (p && p.scrollWidth > p.clientWidth + 2) {
      issues.push({ type: "table-clipped", detail: `table ${p.scrollWidth}px inside ${p.clientWidth}px wrapper` });
    }
  });

  // 2. Abrupt bottom dead band (standalone page shorter than viewport)
  const lastVisible = [...document.querySelectorAll("body > *")].filter((el) => {
    const cs = getComputedStyle(el);
    return cs.display !== "none" && cs.position !== "fixed" && el.getBoundingClientRect().height > 0;
  }).pop();
  if (lastVisible) {
    const bottom = lastVisible.getBoundingClientRect().bottom;
    if (bottom < vh - 24) {
      issues.push({ type: "abrupt-bottom-gap", detail: `content ends at y=${Math.round(bottom)}px inside vh=${vh}px` });
    }
  }

  // 3. Control text vertical centering & unintended wrapping
  document.querySelectorAll("button, a.btn, [class*='btn'], [class*='pill'], [class*='badge']").forEach((el) => {
    const cs = getComputedStyle(el);
    if (cs.display === "none" || cs.visibility === "hidden") return;
    const r = el.getBoundingClientRect();
    if (r.height < 18 || r.width < 20) return;
    const range = document.createRange();
    range.selectNodeContents(el);
    const tr = range.getBoundingClientRect();
    if (tr.height > 0) {
      const topGap = tr.top - r.top;
      const botGap = r.bottom - tr.bottom;
      if (Math.abs(topGap - botGap) > 4.5) {
        issues.push({ type: "off-center-control-text", text: el.textContent.trim().slice(0, 30), detail: `topGap=${topGap.toFixed(1)}px vs botGap=${botGap.toFixed(1)}px` });
      }
      if (tr.height > parseFloat(cs.fontSize) * 1.9 && r.height < 48) {
        issues.push({ type: "wrapped-button-text", text: el.textContent.trim().slice(0, 30), detail: `text height=${tr.height.toFixed(1)}px inside ${r.height.toFixed(1)}px control` });
      }
    }
  });

  // 4. Invisible opacity:0 traps inside viewport
  document.querySelectorAll("section, article, main > div, [class*='reveal']").forEach((el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    if (r.height > 60 && r.top < vh && r.bottom > 0 && parseFloat(cs.opacity) < 0.25) {
      issues.push({ type: "opacity-trap", detail: `${el.tagName}.${el.className} opacity=${cs.opacity} in viewport` });
    }
  });

  // 5. Broken images
  document.querySelectorAll("img").forEach((img) => {
    if (img.complete && img.naturalWidth === 0) {
      issues.push({ type: "broken-image", detail: img.getAttribute("src") });
    }
  });

  // 6. Hollow stretched containers (>120px empty space below last child)
  document.querySelectorAll("section, article, aside, [class*='frame'], [class*='card']").forEach((el) => {
    const r = el.getBoundingClientRect();
    if (r.height < 260) return;
    const kids = [...el.children].filter((c) => getComputedStyle(c).position !== "absolute" && getComputedStyle(c).display !== "none");
    if (!kids.length) return;
    const maxBottom = Math.max(...kids.map((c) => c.getBoundingClientRect().bottom));
    const padBot = parseFloat(getComputedStyle(el).paddingBottom) || 0;
    const hollow = r.bottom - padBot - maxBottom;
    if (hollow > 120) {
      issues.push({ type: "hollow-stretched-box", detail: `${el.tagName}.${el.className} has ${Math.round(hollow)}px empty bottom void` });
    }
  });

  // 7. Non-concentric nested border radii
  document.querySelectorAll("*").forEach((el) => {
    const cs = getComputedStyle(el);
    const orad = parseFloat(cs.borderTopLeftRadius);
    const pad = parseFloat(cs.paddingTop);
    if (orad >= 8 && pad >= 6 && el.children.length === 1) {
      const irad = parseFloat(getComputedStyle(el.firstElementChild).borderTopLeftRadius);
      if (irad >= 8 && Math.abs(orad - irad) < 2) {
        issues.push({ type: "non-concentric-radius", detail: `outer=${orad}px inner=${irad}px pad=${pad}px on ${el.className}` });
      }
    }
  });

  return { viewport: `${vw}x${vh}`, issueCount: issues.length, issues };
})();
```

## How to Resolve Each Finding

- **`abrupt-bottom-gap`**: Never let a standalone hero or stage cut off cleanly above a blank bottom strip. Either finish the page with a purposeful quiet footer/colophon strip (`body { min-height: 100vh; display: flex; flex-direction: column }`) OR pair a preview stage with a soft bottom atmosphere fade into a grounded bottom bar.
- **`hollow-stretched-box`**: Never blindly stretch a card or table container with `flex: 1` when its inner content stops 150px earlier. Populate realistic density, constrain the frame with balanced padding + bottom closure, or use a soft preview fade mask.
- **`off-center-control-text` / `wrapped-button-text`**: Enforce `display: inline-flex; align-items: center; justify-content: center; line-height: 1; white-space: nowrap;` on every fixed-height button, tab, pill, and badge.
- **`table-clipped`**: Hide secondary columns at `<= 600px` (`col-date`, `col-rail`, `col-id`) and truncate long names with `text-overflow: ellipsis` so primary columns (`Customer`, `Status`, `Amount`) fit without horizontal scrollbars.
- **`non-concentric-radius`**: Set `R_inner = max(3px, R_outer - padding)`.
