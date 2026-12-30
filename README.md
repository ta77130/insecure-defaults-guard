# insecure-defaults-guard

Chainguard Check that blocks insecure defaults in pull requests.

## What it checks

- Scans `settings.py` in every pull request
- Fails if `DEBUG = True` is found
- Passes if `DEBUG = False`

## Why

`DEBUG = True` must never reach `main`. It can leak sensitive
information in production, so this guard blocks the merge
before it happens.

## Tested

- `DEBUG = False` → check passes ✅
- `DEBUG = True` → check fails ❌ and blocks the pull request
