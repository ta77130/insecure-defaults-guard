# Insecure Defaults Guard

A GitHub Actions guard that blocks pull requests introducing insecure defaults.

## What it does

- Scans `demo_app.py` in every pull request
- Fails the check if `DEBUG = True` is found
- The check is required, so the pull request cannot be merged until it is fixed

## Why

`DEBUG = True` is useful while developing, but dangerous in production. It can expose error pages, settings, and sensitive information.

This guard catches it automatically before it reaches `main`.

## How to test it

1. Create a new branch
2. Change `DEBUG = False` to `DEBUG = True` in `demo_app.py`
3. Open a pull request
4. The **Insecure Defaults Guard** check will fail and merging will be blocked

## Fix

Set it back to:

```python
DEBUG = False
