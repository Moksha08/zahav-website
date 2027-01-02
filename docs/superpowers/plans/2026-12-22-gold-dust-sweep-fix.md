# Gold Dust Bottom Visibility + Gold Sweep Consistency Fix Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fix two issues in the Zahav website repo (`Moksha08/zahav-website`): (1) Gold Dust particles not visible at bottom/footer of pages; (2) Gold Sweep effect too faint on non-hero headings and logo due to `mix-blend-mode: soft-light` varying by text color.

**Architecture:** Two CSS/JS file edits only. `gold_dust.js`: remove `contain:strict`, add continuous ambient bottom spawning, ensure canvas covers full viewport. `gold_sweep.css`: replace `mix-blend-mode: soft-light` with `screen` blend mode for consistent metallic highlight across all text colors; brighten gradient center. No HTML changes, no framework migration, no unrelated redesign.

**Tech Stack:** Vanilla JS (`gold_dust.js`), CSS (`gold_sweep.css`). Static HTML architecture preserved.

**Spec:** User instruction "Zahav — Gold Dust Bottom + Consistent Gold Sweep Fix".

## Global Constraints

- Fix only gold_dust.js and gold_sweep.css. Do not redesign unrelated sections.
- Do not change typography, font sizes, line heights, spacing, alignment, or responsive layouts.
- Preserve original text visibility at every frame.
- Preserve "crafted" span gold gradient + italic styling.
- Do not use `content: attr(data-sweep-text)` or duplicate text.
- Respect `prefers-reduced-motion`; pause animation when tab hidden.
- Particles must remain behind text/cards/buttons.
- No commit, push, merge, or deploy — preview only.

## Review Focus

1. Gold Dust visible at bottom footer while scrolling and while stationary.
2. Gold Sweep consistent brightness on Hero H1, logo, light H2s, dark H2s.
3. "crafted" span gradient + italic preserved on every animation frame.
4. No duplicate text, no console errors, no layout shift.
5. Desktop and mobile (360px, 768px, 1280px) all pass.

## File Structure

- Modify: `zahav-website/gold_dust.js` — canvas setup + spawning logic
- Modify: `zahav-website/gold_sweep.css` — sweep blend mode + gradient

## Tasks

### Task 1: Gold Dust bottom visibility — canvas & spawning fix

**Files:**

- Modify: `zahav-website/gold_dust.js`

**Interfaces:**

- Consumes: none (standalone IIFE).
- Produces: canvas covering full viewport; continuous ambient particle spawning including bottom area; particles drift upward naturally; `z-index:-1` behind content.

- [ ] **Step 1: Remove `contain:strict` from canvas style**

  In `makeCanvas()`, change `"contain:strict"` to `"contain:paint"` so particles aren't clipped at canvas edges while still enabling paint containment for perf.

- [ ] **Step 2: Add continuous ambient bottom spawning**

  In `init()`, add a recurring timer (e.g., every 900–1400ms) that spawns 1–2 particles at random x positions near `window.innerHeight - 8` (bottom edge of viewport). This keeps dust visible at bottom even when user is not scrolling. Timer must be cleared on `visibilitychange` (tab hidden) and `prefers-reduced-motion`.

- [ ] **Step 3: Keep existing scroll/pointer spawning intact**

  Verify `onScroll` still spawns at bottom edge on scroll; `onPointer`/`onTouchMove` still spawn under cursor/finger. No change to drift direction (upward) or lifetime caps.

- [ ] **Step 4: Run git diff --check**

  Must exit 0.

- [ ] **Step 5: Local preview — bottom dust check**

  Serve site, scroll to footer on homepage and About page, verify particles visible at bottom while stationary and while scrolling.

### Task 2: Gold Sweep consistency — blend mode + gradient fix

**Files:**

- Modify: `zahav-website/gold_sweep.css`

**Interfaces:**

- Consumes: `.z-gold-sweep`, `.z-gold-sweep--block`, `.z-gold-sweep--inline` classes (added by `gold_sweep.js`, unchanged).
- Produces: sweep highlight consistently visible on all text colors (light H1/H2s, dark H2s, logo).

- [ ] **Step 1: Replace `mix-blend-mode: soft-light` with `screen`**

  In `.z-gold-sweep::after`, change `mix-blend-mode: soft-light` to `mix-blend-mode: screen`. Screen mode brightens the underlying text regardless of base color, giving consistent metallic shine on light and dark headings alike.

- [ ] **Step 2: Brighten gradient center stops**

  Increase the peak stop opacity slightly (e.g., `rgba(255, 246, 214, 1)` instead of `0.98`) and deepen the gold stop (`rgba(212, 169, 79, 1)`) for richer metallic contrast on darker text.

- [ ] **Step 3: Keep opacity, keyframes, and structure unchanged**

  Keep `opacity: 0.85` on `::after`, keep `zGoldSweep` keyframes identical, keep `position: relative; display: inline` on `.z-gold-sweep`. No `attr(data-sweep-text)`, no `::after` text content.

- [ ] **Step 4: Run git diff --check**

  Must exit 0.

- [ ] **Step 5: Local preview — sweep consistency check**

  Verify Hero H1, logo, light H2s, dark H2s (Services, Contact), About page H2s all show a similarly noticeable metallic sweep. "crafted" span keeps gradient + italic. No text duplication.

### Task 3: Final verification across devices

**Files:**

- Test: local preview `http://127.0.0.1:8766/index.html` and `http://127.0.0.1:8766/about/index.html`

**Interfaces:**

- Consumes: modified `gold_dust.js` + `gold_sweep.css`.
- Produces: verified behavior across desktop/mobile.

- [ ] **Step 1: Desktop dust check (1280px)**

  Homepage + About: scroll to top, middle, bottom/footer. Dust visible at bottom in all zones, stationary and scrolling. Particles behind footer content.

- [ ] **Step 2: Mobile dust check (360–768px)**

  Same dust checks at mobile widths. Touch interactions spawn dust. Performance smooth (34 desktop / 26 mobile cap).

- [ ] **Step 3: Sweep consistency check (desktop + mobile)**

  Hero H1, logo, light H2s, dark H2s, About page H2s — all show consistent metallic sweep. "crafted" gradient + italic intact. No duplicate text.

- [ ] **Step 4: Console errors check**

  Browser console clean (no new errors from dust/sweep).

- [ ] **Step 5: Report preview URL, modified files, test results**

  Await explicit approval before any git operation.

## Self-Review

- Spec coverage: dust bottom fix (Steps 1–3 Task 1), sweep consistency (Steps 1–3 Task 2), cross-device verification (Task 3). All requirements mapped.
- Step scan: each step is one checkable action.
- Type consistency: no signature changes; CSS class names unchanged; `zGoldSweep` keyframes unchanged.
- Review Focus: all five modes addressed (bottom dust, sweep consistency, crafted span, no duplicate text, console errors).
- Proportion: plan sized for two-file CSS/JS fix; appropriate.

Plan complete. Recommend **Native** execution — two-file change I'm already in context with. Awaiting confirmation before implementation.
