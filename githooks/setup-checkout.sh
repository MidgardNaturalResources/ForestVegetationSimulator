#!/bin/bash
# Environment setup script: puts the repository on the approved branch before Claude Code starts.
# Paste this file into the environment's "Setup script" field.
# It checks out an EXISTING branch of origin (a local tracking branch when none exists yet).
# It never creates a branch on the remote and never fails the session: every path ends with exit 0.
BRANCH="${BRANCH:-Documentation}"
REPO_DIR="${REPO_DIR:-ForestVegetationSimulator}"

# The setup script normally starts in the directory that holds the repository checkouts.
if [ -d "$REPO_DIR/.git" ]; then
  cd "$REPO_DIR" || exit 0
elif [ -d ".git" ] && [ "$(basename "$PWD")" = "$REPO_DIR" ]; then
  :
else
  echo "setup-checkout: repository $REPO_DIR not found; nothing done"
  exit 0
fi

if ! git fetch --quiet origin "$BRANCH"; then
  echo "setup-checkout: cannot fetch origin/$BRANCH; checkout left as it is"
  exit 0
fi

current=$(git symbolic-ref --short -q HEAD)
if [ "$current" = "$BRANCH" ]; then
  echo "setup-checkout: already on $BRANCH"
else
  if git show-ref --verify --quiet "refs/heads/$BRANCH"; then
    git checkout --quiet "$BRANCH" || { echo "setup-checkout: checkout of $BRANCH failed"; exit 0; }
  else
    git checkout --quiet --track "origin/$BRANCH" || { echo "setup-checkout: checkout of origin/$BRANCH failed"; exit 0; }
  fi
  echo "setup-checkout: switched from ${current:-detached HEAD} to $BRANCH"
fi

git merge --ff-only --quiet "origin/$BRANCH" 2>/dev/null || true
exit 0
