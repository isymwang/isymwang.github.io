#!/usr/bin/env bash
set -euo pipefail

branch=google-scholar-stats
stats="$RUNNER_TEMP/stats-branch"
reading="$RUNNER_TEMP/scholar/gs_data.json"
snapshot=_data/scholar.json
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

# A slow run must not overwrite a newer confirmation. Timestamps are UTC ISO 8601.
remote=$(git ls-remote --heads origin "refs/heads/$branch")
if [[ -n "$remote" ]]; then
  git fetch --depth=1 origin "refs/heads/$branch"
  git worktree add --detach "$stats" FETCH_HEAD
  if [[ -f "$stats/gs_data.json" ]] && jq -es '
    .[0].scholar_id == .[1].scholar_id and .[0].updated > .[1].updated
  ' "$stats/gs_data.json" "$reading" >/dev/null; then
    echo "A newer reading was already published." >> "$GITHUB_STEP_SUMMARY"
    exit 0
  fi
else
  git worktree add --detach "$stats" HEAD
  git -C "$stats" switch --orphan "$branch"
fi

cp "$reading" "$RUNNER_TEMP/scholar/gs_data_shieldsio.json" "$stats/"
git -C "$stats" add gs_data.json gs_data_shieldsio.json
if ! git -C "$stats" diff --cached --quiet; then
  git -C "$stats" commit -m "Update citation data"
  git push origin "$(git -C "$stats" rev-parse HEAD):refs/heads/$branch"
fi

# Bundle changed counts in the HTML for visitors who cannot reach either mirror.
# Avoid a main-branch commit for routine checks that change only the timestamp.
if jq -es '.[0].citedby != .[1].citedby or .[0].source != .[1].source or
    (.[1].source == "manual" and .[0].updated != .[1].updated)' "$snapshot" "$reading" >/dev/null; then
  cp "$reading" "$snapshot"
  git add "$snapshot"
  git commit -m "Refresh the homepage citation count" -- "$snapshot"
  git push origin HEAD:refs/heads/main
  # A token-authenticated push does not start a branch-based Pages build.
  if ! gh api --method POST "repos/$GITHUB_REPOSITORY/pages/builds" --silent; then
    echo "::error::The count was saved but Pages did not accept the build. Use Run workflow and enter the confirmed count again."
    exit 1
  fi
fi

jq -r '"### Citations · \(.citedby)\n\n\(if .source == "manual" then "Confirmed by author" else "Google Scholar" end) · \(.updated)"' "$reading" >> "$GITHUB_STEP_SUMMARY"
