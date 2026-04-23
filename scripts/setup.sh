#!/usr/bin/env bash
# One-shot dev setup for ux-auditor.
#
# Installs:
#   - Python venv with Pillow (for screenshot annotation)
#   - Playwright browsers (Chrome, for MCP-driven capture)
#   - librsvg2-bin (for SVG → PNG flow diagrams; apt on Debian/Ubuntu)
#
# Idempotent: safe to re-run. Skips anything already installed.
set -euo pipefail

cd "$(dirname "$0")/.."
ROOT="$(pwd)"
echo "ux-auditor setup in: $ROOT"

# ---- Python venv + Pillow ------------------------------------------------
if [[ ! -d .venv ]]; then
  echo "→ creating .venv"
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --quiet --upgrade pip
pip install --quiet Pillow
echo "→ Pillow installed in .venv"

# ---- Playwright (Chrome for MCP) ----------------------------------------
if ! command -v npx >/dev/null 2>&1; then
  echo "!! npx not found. Install Node.js 18+ first: https://nodejs.org" >&2
else
  echo "→ installing Playwright Chrome (skip if already present)"
  npx --yes playwright install chrome || true
fi

# ---- rsvg-convert (for flow diagrams) -----------------------------------
if ! command -v rsvg-convert >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    echo "→ installing librsvg2-bin (sudo)"
    sudo apt-get install -y librsvg2-bin || echo "!! apt install failed, install manually"
  elif command -v brew >/dev/null 2>&1; then
    echo "→ installing librsvg (brew)"
    brew install librsvg || echo "!! brew install failed"
  else
    echo "!! install librsvg2-bin / librsvg manually (needed for SVG→PNG)" >&2
  fi
else
  echo "→ rsvg-convert already installed"
fi

cat <<'EOF'

Setup complete.

Next steps:
  1. Fill templates/project-brief.md with the product you're auditing.
  2. Read PLAYBOOK.md (or PLAYBOOK.ua.md) before starting.
  3. Start Claude Code in this directory — CLAUDE.md will load the playbook.
  4. Preview deliverable locally:
       source .venv/bin/activate
       python3 -m http.server 8765

EOF
