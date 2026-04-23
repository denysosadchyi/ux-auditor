# UX Audit Playbook

How to run a conversion-focused UX audit end-to-end. This is the authoritative workflow for every audit produced in this repo. Read it before touching a screenshot.

> 🇺🇦 Ukrainian mirror: [PLAYBOOK.ua.md](PLAYBOOK.ua.md) — same structure, translated.

---

## 1. Purpose and scope rules

- **Anchor on one metric.** Every audit declares its north-star metric up front (conversion, activation, retention — whatever the client sells against). Every finding must trace back to "this costs {metric}". No generic UX advice.
- **Roles matter.** Most products have two or more distinct user roles (buyer/seller, client/provider, admin/user). Evaluate each separately. Say which role a finding affects.
- **Business model anchor.** Fill in `templates/project-brief.md` before starting. It pins down delivery model, pricing, policies. Never recommend patterns that violate the business model (e.g., subscription locks for a one-off purchase product).
- **Working vs. final language.** You can work in any language, but the deliverable language is agreed with the client up front (this repo ships EN + UA templates).
- **Ask before assuming.** If a screen is not provided, ask. If a flow is behind auth and you have no account, document that as an open question. Don't guess what's behind it.

---

## 2. Research before analysis

**This is the #1 lesson from repeat runs.** It is always tempting to write findings from surface-level observation. Resist. Every audit must do the research phase first.

### 2.1 Mandatory research phase (before writing any findings)

1. **Read all public info pages:** /about, /faq, /terms, /privacy, /pricing. Extract business rules (cancellation policy, fees, delivery modes, refund terms).
2. **Log in with test accounts for every role** and walk the full post-auth flow. Don't assume what's behind auth.
3. **Test multiple entities** (different listings, products, categories, price points, variations). One example is not a sample. Minimum **three** before claiming a bug is systemic.
4. **Check competitors** (see §3). The audit must reference how comparable products handle the same patterns.
5. **Verify every claim with DOM queries** when something looks like a bug. `offsetParent === null` is proof. "Looks hidden in the screenshot" is not.

### 2.2 Common mistakes this phase prevents

- Calling something "missing" when it lives behind auth.
- Calling an intentional design choice a bug (unified signup, single-CTA landing, etc.).
- Flagging marketing illustrations (phone mockups, dashboard samples) as trust issues.
- Declaring a pattern "high-converting" without a citation.

### 2.3 Claims that need sources

Every number or industry norm must be cited:
- **Traffic split (mobile %)** — cite Google/Ipsos, Statista, or the client's own analytics. Never say "60% of traffic is mobile" without attribution.
- **Competitor behavior** — cite the specific competitor and what they do. "Airbnb shows availability before login" is testable. "Industry best practice" is not.
- **Conversion lift from a recommendation** — either cite a study/case or say "expected lift is unquantified". Don't use words like "high-converting" without data.

Save everything into `research-notes.md` before opening the audit template.

---

## 3. Competitor benchmarking (required section)

**Every audit must include a competitor review.** Not a full competitive analysis — a focused check of how 3–4 comparable products handle the same UX patterns you're evaluating.

### Who to check

- **Direct** — same category, same business model.
- **Adjacent** — overlapping category, different business model (useful for alternative patterns).
- **UX reference** — best-in-class marketplaces/booking/checkout products (Airbnb, Booking, Stripe, Linear) that set user expectations even across categories.

### What to check per competitor

1. How the primary action is presented (before login vs. after).
2. Step count from entry to conversion.
3. Mobile detail page: price + title placement, above/below fold.
4. Trust signals (rating, reviews, verified badge) relative to CTA.
5. Empty / no-results states.

### How to reference in the audit

Don't say "Airbnb does X so we should too." Say: "Airbnb, Thumbtack and ClassPass all show availability before login. Users trained by these products expect it. {Product} hides it behind auth, which breaks the mental model."

Explain **why** the comparison is relevant: these products set user expectations, not business-model targets.

Save competitor screenshots to `screenshots/competitors/` for evidence.

---

## 4. Directory layout

```
<your-audit-project>/
├── PLAYBOOK.md                   ← this file (authoritative workflow)
├── PLAYBOOK.ua.md                ← UA mirror
├── CLAUDE.md                     ← auto-loaded by Claude Code
├── README.md                     ← quick start for humans
├── .gitignore
├── .claude/skills/               ← Claude skills (see §16)
├── scripts/
│   ├── annotate.py               ← DOM-driven screenshot annotation
│   ├── upload-to-catbox.sh       ← image hosting for Notion
│   └── setup.sh                  ← one-shot dev env
├── templates/
│   ├── audit.en.html             ← EN deliverable skeleton
│   ├── audit.ua.html             ← UA deliverable skeleton
│   ├── research-notes.md         ← research phase template
│   └── project-brief.md          ← client intake form
└── screenshots/                  ← per-audit screenshots live here
    └── competitors/
```

**Screenshot naming convention:**
- Desktop viewport: `NN-{screen-id}-desktop.png`
- Desktop fullpage: `NN-{screen-id}-fullpage.png`
- Mobile: `mNN-{screen-id}-mobile.png`
- Annotated copy: append `-annotated` before `.png`
- Competitors: `{competitor}-{screen}.png` in `screenshots/competitors/`

---

## 5. Tools and setup

**MCP servers (required):**
- `playwright` — navigation, screenshots, DOM queries.

**Local binaries:**
- Node.js 18+ (for Playwright and MCP).
- Python 3.10+ (for annotation).
- Chrome (install via `npx playwright install chrome`).
- `librsvg2-bin` (for SVG → PNG conversion when publishing flow diagrams).
- Python venv at `./.venv` with Pillow.

Run `bash scripts/setup.sh` to install everything in one shot.

**Viewports (default):**
- Desktop: **1440 × 900**.
- Mobile: **390 × 844** (iPhone 14).

**Preview deliverable locally:**
```bash
source .venv/bin/activate && python3 -m http.server 8765
```

---

## 6. Flow walkthrough — capture rules

For each screen in scope:

1. **Navigate** with `browser_navigate`.
2. **Wait** 2 seconds minimum (videos and async content hydrate late).
3. **Viewport screenshot** — required for every screen in the report.
4. **Fullpage screenshot** — when the screen extends below the fold.
5. **DOM interrogation** — run `browser_evaluate` whenever a finding depends on element presence/position. Document the query result in the finding as proof.

**DOM-driven discovery.** Always prefer DOM queries over eyeballing. "The price is hidden" is a guess; `getComputedStyle(el).display === 'none'` is proof.

**Empty / error states are not optional.** For search, always trigger:
- Nonsense query (zero results).
- Filter combinations that exclude everything.
- Required-field errors on forms.

**Multiple instances before declaring a systemic bug.** See §2.1.

---

## 7. Finding format (per screen)

Every screen gets:

1. **One-sentence description** of what the screen is trying to do.
2. **Findings table:** `| # | Finding | Severity | Recommendation |`.
3. **Top 1–2 priorities callout** at the end of the screen section.

**Finding ID format:** `{screen-prefix}{number}`. Suggested prefixes:
- `L` landing · `S` search · `D` detail · `A` auth · `C` checkout · `P` provider/onboarding
- `ML`/`MS`/`MD`/`MA` for mobile variants
- `W` wizard · `T` dashboard

**Every recommendation must be buildable.** If an engineer can't start from it, it's not specific enough. "Improve hierarchy" is not buildable. "Move price above CTA at mobile breakpoint; increase weight to 600" is.

**Every claim must be sourced.** "This is industry standard" needs a named example. "Users expect X" needs evidence (competitor screenshot, published research, or at minimum "based on [Product] and [Product] patterns").

---

## 8. Severity rubric

| Severity | Definition | Evidence needed |
|---|---|---|
| **Critical** | Directly blocks or kills the primary conversion. User can't proceed or can't make an informed decision. | DOM proof + screenshot. Must explain what's blocked and how. |
| **Major** | Noticeable conversion drag. User can proceed but with friction or false mental model. | Screenshot or DOM proof. |
| **Minor** | Polish or edge-case. Worth fixing but doesn't change the funnel. | Screenshot sufficient. |

**Never label Critical without a sentence explaining why.** Severity inflation erodes trust. When in doubt, downgrade.

---

## 9. Effort rubric

| Effort | Definition |
|---|---|
| **S** | < 1 day. CSS, copy, single DOM change. |
| **M** | 2–5 days. Component refactor, new form step. |
| **L** | > 1 week. Backend/data model change. |

Estimate conservatively. Underestimating makes the priority list useless.

---

## 10. Master prioritized list

Ranked by **severity × effort**, cheapest critical wins first.

**Sequencing principle:** Phase 1 = cheap critical wins (CSS/copy). Phase 2 = main redesign pillar. Phase 3+ = supply-side / polish.

---

## 11. Annotation conventions

- **Only red rectangles and red arrows.** No text on images.
- **Coordinates from DOM** (`getBoundingClientRect()`), not eyeballed.
- **Never annotate empty space.** If the finding is "something is missing here", don't draw a rect around nothing. The finding lives in the text, not the screenshot.
- **Never annotate decorative/marketing elements** (phone mockups, illustrations) unless the finding is about a real UI bug inside them.
- **Style:** red `#DC2626`, rect stroke 4px (3px mobile), arrow 5px, padding 8px, arrow length ~90px.

All of this is codified in `scripts/annotate.py`. Fill in the `JOBS` list at the bottom and run.

---

## 11a. Flow diagrams

**Source format: SVG.** Hand-authored, version-controlled in `screenshots/flow-*.svg`. Don't use Mermaid — Notion doesn't render it reliably. Don't embed inline `<svg>` in the HTML either; that prevents Notion from reusing the diagrams.

**Build pipeline (three targets from one source):**

1. **HTML audit** — embed the SVG via `<img src="screenshots/flow-client.svg">`. Browsers render SVG as images, it scales cleanly.
2. **Notion** — convert SVG → PNG (Notion doesn't render external SVG reliably), upload PNG to catbox.moe, embed via `![](https://files.catbox.moe/...)`.
3. **Print / PDF** — the PNG also works when the HTML is printed.

**SVG → PNG conversion:**
```bash
rsvg-convert -o flow-client.png --width=1400 flow-client.svg
```
Width 1400 gives enough resolution for Notion's image zoom without being huge.

**Upload to catbox (anonymous, permanent):**
```bash
bash scripts/upload-to-catbox.sh screenshots/flow-client.png
```

**Design constants:** viewBox `900 × 130` for linear flows, `900 × 200` for branching. Rect blocks `112–180 × 55–60px`, `rx=8`. Font `-apple-system, 'Segoe UI', Roboto, sans-serif`. Friction/warning style: fill `#fffbeb` stroke `#d97706`. Entry/highlight style: fill `#eff6ff` stroke `#1aa7e8`. Normal: fill `#fff` stroke `#e5e7eb`. Arrow colors match the node they point to.

---

## 11b. Notion-specific rules (learned the hard way)

**Full-width is UI-only.** Notion API doesn't expose `is_full_width` for non-database pages. `update_properties` accepts arbitrary keys without error but they have no effect. The user has to toggle "Full width" manually via `···` menu.

**Parent IDs: teamspace ID ≠ page ID.** `notion-get-teams` returns a team/workspace ID, but that's not a valid parent for `create-pages`. Either create as a workspace-level private page (no parent) and let the user move it, or find a specific page inside the team first.

**Tables: one row per line, tabs for indentation.** Compact single-line HTML like `<tr><td>A</td><td>B</td></tr><tr><td>C</td>` parses into a single mega-row. Use:

```
<table header-row="true" fit-page-width="true">
	<tr>
		<td>cell</td>
		<td>cell</td>
	</tr>
	<tr>
		<td>cell</td>
		<td>cell</td>
	</tr>
</table>
```

Use tabs for indentation (Notion's markdown spec requires it).

**`fit-page-width="true"` on every findings table.** Otherwise tables center narrow and look awkward on full-width pages.

**Callout children are indented.** `update_content` with `old_str` inside a callout block inserts the NEW content as children of that callout (indented, wrapped). Almost never what you want. Either anchor on text AFTER the callout closes, or use `replace_content`.

**Images need public URLs.** Notion can't access localhost or LAN servers. Catbox is simplest (anonymous, permanent). Imgur needs a Client-ID. Local HTTP servers don't work.

**Catbox can silently upload zero-byte files.** Always verify the URL returns content > 0 bytes before embedding. `scripts/upload-to-catbox.sh` does this automatically.

**Mermaid code blocks don't render reliably.** Use PNG (§11a). Mermaid syntax shows as raw text.

**`update_content` vs `replace_content`:**
- `update_content` — small edits where you have a unique anchor string not inside a nested block.
- `replace_content` — structural rewrites. Pass the complete new page body. Required when callout/toggle nesting has accumulated.

**Hard-to-match anchors.** If `old_str` contains chars Notion rendered differently (`$` → `\$`, `{` → `\{`), the match fails. Fetch the page and copy the exact text from the fetch output.

---

## 12. Document rules

### Self-contained
The HTML is a standalone deliverable. Never reference external file paths, folder structures, or source files in document text. Reader opens one HTML and sees everything.

### Voice: first person singular
Always "I", never "we". One designer wrote this. "I walked the flow", "I verified with test accounts."

### Human tone
- Minimize em-dashes (2–3 per doc max). Use periods, commas, parentheses.
- Use contractions in EN (don't, can't, it's).
- Be direct, not diplomatic. "This breaks X" — not "this may potentially impact X".
- Vary sentence rhythm. Not every finding should follow the same template.
- Drop occasional articles/commas for naturalness. Not sloppy — human.
- No "Furthermore", "Additionally", "Consequently". Start with "And" or "But" if needed.
- UA version: natural product-designer Ukrainian. IT-суржик where it sounds natural (юзер, фіксити, фолбек). Not academic.

### Accessibility section (required)
Every audit includes a basic WCAG 2.1 AA check:
- Color contrast ratios on key elements (CTA buttons, body text, form labels).
- Keyboard navigation (can the user tab through the booking flow?).
- Screen reader landmarks (headings, ARIA labels, alt text).
- Touch targets on mobile (44×44pt iOS HIG, 48×48dp Android, WCAG 2.1 AA 44×44 CSS pixels).
- **Active / interactive element size.** For every tappable control (checkbox, radio, chip, icon button), measure the visual size and the hit area separately. Visual size should be ≥ 24pt for clarity, hit area ≥ 44pt for reliable tap. When active/inactive states differ only by a tiny mark, the active state is easy to miss — call it out.

---

## 13. Quality gates (pre-delivery checklist)

- [ ] **Form/filter layout check.** For every screen with a grid of checkboxes/chips/fields: does the column count stay consistent row-to-row? Flex-wrap with uneven label widths produces unpredictable layouts and reads as a broken design. Call it out.
- [ ] **Active-element size check.** Tappable controls ≥ 44pt hit area, ≥ 24pt visual size. Active/inactive states visually distinct at a glance. Red reserved for destructive actions only.
- [ ] Every finding has severity + justification sentence.
- [ ] Every recommendation is engineer-handoff-ready.
- [ ] Every screen has top 1–2 priorities callout.
- [ ] Master list sorted by severity × effort.
- [ ] Every critical finding has an annotated screenshot.
- [ ] HTML renders without missing images.
- [ ] "Out of scope / open questions" is honest.
- [ ] No generic UX advice ("improve hierarchy", "make it modern").
- [ ] No unsourced industry claims ("60% mobile" without citation).
- [ ] No "we" in document voice. All first person "I".
- [ ] No external file path references in document text.
- [ ] Em-dash count ≤ 3 in the whole document.
- [ ] Competitor benchmark section exists with named products.
- [ ] Accessibility section exists.
- [ ] Grep for `" we "` (author voice), `/audit/`, `.md` references before delivery.
- [ ] Tested 3+ instances before claiming a bug is systemic.

---

## 14. Commercial scope anchor

Default engagement shape (adjust in `project-brief.md`):

1. Flow mapping (~2h)
2. Heuristic evaluation of desktop web (~3h)
3. Mobile web review (~2h)
4. Native app review — optional (~2–4h)
5. Prioritized recommendations report (~3h)

Typical total: **10–14 hours**. Flag scope creep explicitly.

---

## 15. Re-running the audit after a release

1. Install deps if needed (`bash scripts/setup.sh`).
2. Walk flows in Playwright, retaking screenshots (overwrite existing).
3. Re-run DOM queries — positions shift after release.
4. Update rect constants in `scripts/annotate.py`, regenerate.
5. Update findings. Fixed findings: strike-through + "Resolved {date}" note, don't delete.
6. Re-check competitors — they ship too.

---

## 16. Claude Code integration

This repo ships with Claude skills in `.claude/skills/`:

- `run-audit` — orchestrator. Starts the audit workflow from brief → research → capture → findings → deliverable.
- `annotate-screenshot` — rewrites `scripts/annotate.py` JOBS for the current screens.
- `upload-image` — runs `upload-to-catbox.sh` with verification.
- `publish-to-notion` — converts HTML deliverable to Notion, applying §11b rules.
- `flow-diagram` — builds SVG flow diagrams following §11a constants.

Start Claude Code inside this repo. `CLAUDE.md` loads automatically and points Claude at this playbook.

---

## 17. Lessons carried forward

These were painful to learn. Don't relearn them.

**Analysis mistakes**
- Calling something "missing" before walking the post-auth flow. → Log in with test accounts first.
- Framing an intentional design as a bug. → Ask the client about product intent.
- Flagging decorative illustrations. → When a finding feels nitpicky, check if 5+ peer products do the same thing. If yes, drop it.
- Unsourced "high-converting" claims. → Every industry claim gets cited or softened.

**CSS mechanism mistakes**
- Paraphrasing the CSS ("hidden via `visible:false`"). → Copy the exact class/property from DOM computed styles. Engineers will search for it verbatim.

**Visual mistakes**
- Annotating empty space. → Never draw a rect around absence. Write it in text.
- Annotating marketing mockups. → Only annotate real UI components.

**Citation mistakes**
- Referencing competitors without justifying relevance. → State **why** the comparison sets expectations.
- Composite sources ("Google/Ipsos/Statista says..."). → Cite the specific report or soften the claim.

**Notion-specific mistakes** — see §11b.

**Voice / tone mistakes**
- "We verified" → "I verified". First person singular, always.
- Em-dashes everywhere and perfect parallel sentences read as AI. → ≤ 3 em-dashes per doc, contractions, varied rhythm.
