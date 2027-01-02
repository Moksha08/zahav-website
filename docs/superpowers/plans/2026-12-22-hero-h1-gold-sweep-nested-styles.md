# Hero H1 Gold Sweep Nested-Styles Preservation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fix Gold Sweep so the metallic sweep preserves the Hero H1's nested HTML styling (the "crafted" span's gold gradient, italic styling, background-clip text) without creating a flattened duplicate of the entire heading text via `content: attr(data-sweep-text)`.

**Architecture:** Apply the sweep gradient directly to the original `.z-gold-sweep` element's `background-image` with `background-clip:text` and `color: transparent`, instead of painting it on a `::after` pseudo-element that copies plain text. The original element keeps its own foreground colors; child spans (like "crafted") paint their own backgrounds on top, so nested gradients and italics survive every animation frame. No HTML changes; no new JS.

**Tech Stack:** CSS only (`gold_sweep.css`). No JS, no HTML edits, no framework migration.

**Spec:** User instruction "ZAHAV — CRITICAL HERO H1 GOLD SWEEP FIX" (ZAHAV website repo `Moksha08/zahav-website`, local clone at `zahav-website/`).

## Global Constraints

- Do not modify the original H1 HTML.
- Do not change font size, font family, font weight, line height, alignment, margins, width or responsive breakpoints.
- Do not cause heading wrapping or layout shifts.
- Keep Gold Sweep working on other eligible headings (logo, h1, h2).
- No duplicate text overlays; no `content: attr(data-sweep-text)` on `.z-gold-sweep`.
- Preserve `prefers-reduced-motion` behavior.
- Preview only: no commit, push, merge, or deploy.

## Review Focus

1. Nested span ("crafted") gradient + italic visible at every animation frame — if the parent sweep background paints over child span text, nested styles are lost.
2. Hero H1 dimensions / alignment / line breaks unchanged — applying background to the inline element must not alter layout boxes.
3. Sweep still animates on logo and other headings — same CSS class, same animation name, just different paint target.
4. No duplicate text nodes in DOM — removing `content: attr(...)` must not leave phantom text.
5. Mobile wrap behavior — hero H1 wraps at small widths; sweep must travel across wrapped lines without shifting layout.

## File Structure

- Modify: `zahav-website/gold_sweep.css` — replace `::after` duplicate-text approach with direct element background sweep.

## Tasks

### Task 1: Rewrite Gold Sweep CSS to paint on the original element

**Files:**

- Modify: `zahav-website/gold_sweep.css`

**Interfaces:**

- Consumes: `.z-gold-sweep`, `.z-gold-sweep--block`, `.z-gold-sweep--inline` classes added by `gold_sweep.js` (unchanged).
- Produces: `.z-gold-sweep` paints the moving metallic band directly on its own text via `background-image` + `background-clip:text`; `::after` no longer exists for this purpose; `zGoldSweep` keyframes unchanged.

- [ ] **Step 1: Replace `::after` duplicate-text block with direct element sweep**

  Replace lines 24–54 (the `.z-gold-sweep::after` rule) so that `.z-gold-sweep` itself carries:
  - `color: transparent` (overrides Tailwind via later load order — verified: `gold_sweep.css` loads after `index-BQTxurkX.css`)
  - `background-image`: same champagne→gold→champagne sweep gradient
  - `background-size: 260% 100%`, `background-repeat: no-repeat`, `background-position: 175% 50%`
  - `-webkit-background-clip: text`, `background-clip: text`
  - `animation: zGoldSweep 6s cubic-bezier(0.45, 0, 0.55, 1) 1s infinite`
  - Keep `position: relative; display: inline;` on `.z-gold-sweep`

  Keep `.z-gold-sweep--block` and `.z-gold-sweep--inline` unchanged. Keep `zGoldSweep` keyframes unchanged.

- [ ] **Step 2: Verify no `content: attr(data-sweep-text)` remains**

  grep `gold_sweep.css` for `data-sweep-text` and `::after` → must be zero matches.

- [ ] **Step 3: Run git diff --check**

  Run `git diff --check` in `zahav-website/` → must exit 0 (no whitespace errors).

- [ ] **Step 4: Local preview verification**

  Serve `zahav-website/` locally (python http.server). Open `index.html` and `about/index.html`. In browser DevTools:
  - Hero H1 `color: transparent` computed; `background-clip: text` present; sweep animation running.
  - "crafted" span keeps its own `background-image` gold gradient + `background-clip: text` + `color: transparent` + `font-style: italic`.
  - No `::after` pseudo-element text duplicated in DOM for Hero H1.
  - Logo and section headings still animate.

- [ ] **Step 5: Show preview to user**

  Report the local preview URL and the complete `git diff`. Wait for explicit approval before any git commit/push.

## Self-Review

- Spec coverage: every requirement (no HTML change, preserve nested styles, no duplicate text, keep other headings working, mobile-safe) maps to a step above. No gaps.
- Step scan: each step is one checkable action; no step decides nothing.
- Type consistency: no JS signature changes; CSS class names unchanged; `zGoldSweep` keyframes unchanged.
- Review Focus: all five failure modes addressed (nested span, dimensions/alignment, other headings, no duplicate text, mobile wrap).
- Proportion: plan is appropriately sized for a single-file CSS change; no code blocks beyond the CSS rule description.

Plan complete. I recommend **Native** execution — this is a single-file CSS change I'm already in context with; fastest path to a working preview. Please confirm the plan captures what you want and that we should proceed with Native implementation.
