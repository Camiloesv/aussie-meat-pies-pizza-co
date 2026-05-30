# Backup — Aussie Meat Pies & Pizza Co

Everything needed to recreate this repo (main + 10 PRs) on another GitHub account.

## Contents

- `repo.bundle` — full git bundle (all branches + all commits).
- `prs.json` — metadata of the 10 PRs (title, body, head branch, base branch).
- `rebuild-repo.sh` — Linux/macOS script that rebuilds everything on a target account.
- `aussie-meat-pies-backup.tar.gz` — all three files in one tarball, easy to share.

## How to restore

```bash
# 1. Extract anywhere
tar xzf aussie-meat-pies-backup.tar.gz
cd backup

# 2. Make sure you're logged into the GitHub account you want to host on
gh auth status

# 3. Run the rebuild script
chmod +x rebuild-repo.sh
./rebuild-repo.sh your-username/aussie-meat-pies-pizza-co
```

You'll end up with a brand-new repo on `your-username` with `main` and 10 open PRs.

## Requirements

- `git`
- `gh` (GitHub CLI) authenticated as the target account
- `jq`
