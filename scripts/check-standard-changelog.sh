#!/usr/bin/env bash
set -euo pipefail
files=$(git diff --no-renames --name-only "$1...$2" -- docs/STANDARD.md CHANGELOG.md)
if grep -qxF 'docs/STANDARD.md' <<< "$files"; then
  if ! grep -qxF 'CHANGELOG.md' <<< "$files" || ! git cat-file -e "$2:CHANGELOG.md"; then
    echo 'STANDARD.md changed without a CHANGELOG entry'
    exit 1
  fi
  delta=$(git diff --no-ext-diff --unified=0 "$1...$2" -- CHANGELOG.md)
  if ! grep -q '^+- [^[:space:]]' <<< "$delta"; then
    echo 'STANDARD.md changed without a CHANGELOG entry'
    exit 1
  fi
fi
