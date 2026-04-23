# ux-auditor

A repeatable toolkit for running conversion-focused UX audits. Clone it, fill in the brief, start Claude Code — and you have the same workflow, skills and tooling used to ship professional UX audits.

> 🇺🇦 Українською нижче.

---

## What's in the box

- **`PLAYBOOK.md`** — the authoritative workflow: research, capture, findings, annotation, voice, quality gates. EN.
- **`PLAYBOOK.ua.md`** — Ukrainian mirror.
- **`CLAUDE.md`** — auto-loaded by Claude Code. Scopes Claude as a solo senior product designer and points at the playbook.
- **`.claude/skills/`** — Claude skills for each phase: `run-audit`, `annotate-screenshot`, `upload-image`, `publish-to-notion`, `flow-diagram`.
- **`scripts/`** — `annotate.py` (DOM-driven red-rect overlays), `upload-to-catbox.sh` (image hosting with 0-byte detection), `setup.sh` (one-shot dev env).
- **`templates/`** — HTML audit skeletons (EN + UA), `research-notes.md`, `project-brief.md`.

## Requirements

- Node.js 18+
- Python 3.10+
- Chrome (Playwright installs it)
- `librsvg2-bin` for SVG → PNG (for flow diagrams)
- Claude Code with Playwright MCP configured (Notion MCP optional)

## Quick start

```bash
git clone <your-fork-or-this-repo> ux-auditor
cd ux-auditor
bash scripts/setup.sh
```

`setup.sh` creates `.venv`, installs Pillow, runs `npx playwright install chrome`, and installs `librsvg2-bin` if available.

Then:

```bash
cp templates/project-brief.md project-brief.md
# fill it in — north-star metric, roles, scope, competitors

cp templates/research-notes.md research-notes.md
# will be filled during Phase 1

cp templates/audit.en.html my-product-ux-audit.html
# or templates/audit.ua.html for a Ukrainian deliverable
```

Start Claude Code in this directory. `CLAUDE.md` loads automatically and tells Claude to follow `PLAYBOOK.md`. Say `"let's start the audit for <product>"` and the `run-audit` skill takes over.

## Preview the deliverable locally

```bash
source .venv/bin/activate
python3 -m http.server 8765
# open http://localhost:8765/my-product-ux-audit.html
```

## Repo layout

```
ux-auditor/
├── README.md
├── PLAYBOOK.md                  ← main workflow (EN)
├── PLAYBOOK.ua.md               ← UA mirror
├── CLAUDE.md                    ← auto-context for Claude Code
├── .claude/skills/              ← orchestrator + utility skills
│   ├── run-audit/SKILL.md
│   ├── annotate-screenshot/SKILL.md
│   ├── upload-image/SKILL.md
│   ├── publish-to-notion/SKILL.md
│   └── flow-diagram/SKILL.md
├── scripts/
│   ├── setup.sh
│   ├── annotate.py
│   └── upload-to-catbox.sh
├── templates/
│   ├── audit.en.html
│   ├── audit.ua.html
│   ├── research-notes.md
│   └── project-brief.md
└── screenshots/                 ← per-audit captures
    └── competitors/
```

## Core principles (copied from PLAYBOOK for the hurried reader)

1. **Anchor on one metric.** Every finding ties back to the product's north-star metric. No generic UX advice.
2. **Research before analysis.** Log in with test accounts, test 3+ instances, check competitors — before writing any findings.
3. **DOM proof.** `getBoundingClientRect()` / `getComputedStyle()` over eyeballing.
4. **First-person singular voice.** One designer wrote this. "I walked", never "we walked".
5. **Engineer-buildable recommendations.** Exact class, property, copy, layout rule. Not "improve hierarchy".
6. **Cite every industry claim** or soften it.

Full rules and rubrics live in `PLAYBOOK.md`.

---

# 🇺🇦 ux-auditor — українською

Repeatable-тулкіт для UX-аудитів під конверсію. Клонуєш, заповнюєш бриф, запускаєш Claude Code — і отримуєш той самий воркфлоу, скіли і тулінг, яким робляться професійні UX-аудити.

## Швидкий старт

```bash
git clone <репо> ux-auditor
cd ux-auditor
bash scripts/setup.sh

cp templates/project-brief.md project-brief.md    # заповни: метрика, ролі, скоуп
cp templates/audit.ua.html my-product-ux-audit-ua.html
```

Запусти Claude Code тут. `CLAUDE.md` підхопить `PLAYBOOK.ua.md` і поведе тебе фазами: research → capture → знахідки → анотації → доставка.

Превʼю:
```bash
source .venv/bin/activate && python3 -m http.server 8765
```

## Що дає репо

- `PLAYBOOK.ua.md` — повний воркфлоу українською.
- `.claude/skills/` — скіли Claude для кожної фази.
- `scripts/annotate.py` — DOM-точні червоні рамки.
- `scripts/upload-to-catbox.sh` — хостинг для Notion із перевіркою 0-байтних заливів.
- Шаблони HTML (EN + UA) зі збереженим стилем deliverable.

## Принципи коротко

1. Одна ключова метрика. Кожна знахідка — до неї.
2. Research перед аналізом. Логін тестовими акаунтами, 3+ інстансів, конкуренти.
3. DOM як доказ.
4. Перша особа однини. «Я пройшов», не «ми пройшли».
5. Buildable рекомендації. Точний клас, property, копія.
6. Джерело на кожну індустріальну заяву.

Повні правила — в `PLAYBOOK.ua.md`.
