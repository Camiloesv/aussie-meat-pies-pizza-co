#!/usr/bin/env bash
# Rebuild the Aussie Meat Pies & Pizza Co repo (with all 10 PRs) on a fresh GitHub account.
#
# Usage:
#   ./rebuild-repo.sh <owner>/<new-repo-name>
#
# Requirements:
#   - git, gh (GitHub CLI), jq
#   - gh auth login already done as <owner>
#
# What it does:
#   1. Creates an empty public repo at <owner>/<new-repo-name>.
#   2. Restores main + all 10 feature branches from repo.bundle.
#   3. Pushes everything to the new remote.
#   4. Recreates all 10 Pull Requests from prs.json.

set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: $0 <owner>/<new-repo-name>"
  exit 1
fi

TARGET="$1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUNDLE="$SCRIPT_DIR/repo.bundle"
PRS_JSON="$SCRIPT_DIR/prs.json"

for cmd in git gh jq; do
  command -v "$cmd" >/dev/null || { echo "ERROR: $cmd is required."; exit 1; }
done
[ -f "$BUNDLE" ]  || { echo "ERROR: $BUNDLE not found."; exit 1; }
[ -f "$PRS_JSON" ] || { echo "ERROR: $PRS_JSON not found."; exit 1; }

WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT

echo "==> Cloning bundle into $WORKDIR ..."
git clone "$BUNDLE" "$WORKDIR/repo"
cd "$WORKDIR/repo"

# Make sure every remote branch becomes a local branch we can push.
for ref in $(git branch -r | grep -v '\->' | sed 's|origin/||'); do
  git branch --track "$ref" "origin/$ref" 2>/dev/null || true
done

echo "==> Creating GitHub repo $TARGET ..."
gh repo create "$TARGET" --public --description "Game 1: The Meat Pie Translator" >/dev/null

NEW_URL="https://github.com/$TARGET.git"
git remote remove origin
git remote add origin "$NEW_URL"

echo "==> Pushing all branches to $TARGET ..."
git push --all origin

echo "==> Recreating 10 Pull Requests ..."
# prs.json is sorted newest-first by gh; reverse so PR numbers come out in original order.
jq -c '. | reverse | .[]' "$PRS_JSON" | while read -r row; do
  TITLE=$(echo "$row" | jq -r '.title')
  BODY=$(echo "$row" | jq -r '.body')
  HEAD=$(echo "$row" | jq -r '.headRefName')
  BASE=$(echo "$row" | jq -r '.baseRefName')
  echo "    PR: $TITLE  ($HEAD -> $BASE)"
  gh pr create --repo "$TARGET" --base "$BASE" --head "$HEAD" --title "$TITLE" --body "$BODY" >/dev/null
done

echo ""
echo "Done. Repo restored at https://github.com/$TARGET with 10 open PRs."
