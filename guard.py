import os, re, sys

PATTERNS = [
    (r"(?i)\bDEBUG\s*[:=]\s*(true|1)\b", "DEBUG mode is enabled"),
    (r"(?i)verify\s*=\s*False", "TLS certificate verification is disabled"),
    (r"(?i)rejectUnauthorized\s*:\s*false", "TLS certificate verification is disabled"),
    (r"NODE_TLS_REJECT_UNAUTHORIZED\s*[:=]\s*['\"]?0", "TLS verification is disabled via environment"),
    (r"(?i)(Access-Control-Allow-Origin|cors[^=]*origin)\s*[:=]\s*['\"]\*['\"]", "CORS allows every origin"),
    (r"(?i)ALLOWED_HOSTS\s*=\s*\[['\"]\*['\"]\]", "ALLOWED_HOSTS allows every host"),
    (r"\bcurl\b[^|\n]*\s(-k|--insecure)\b", "curl skips TLS verification"),
    (r"\bchmod\s+(-R\s+)?777\b", "chmod 777 makes files world-writable"),
    (r"(?i)\bssl\s*[:=]\s*(false|0)\b", "SSL appears to be disabled"),
]

SKIP_DIRS = {".git", ".chainguard", "node_modules", "__pycache__"}
SKIP_FILES = {"guard.py", "README.md", "LICENSE"}

found = []
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for name in files:
        if name in SKIP_FILES:
            continue
        path = os.path.join(root, name)
        try:
            lines = open(path, encoding="utf-8", errors="ignore").readlines()
        except OSError:
            continue
        for num, line in enumerate(lines, 1):
            for pattern, message in PATTERNS:
                if re.search(pattern, line):
                    found.append(f"{path}:{num}: {message}\n    {line.strip()}")

if found:
    print("FAIL: insecure defaults found. Fix these before merging:\n")
    print("\n".join(found))
    sys.exit(1)

print("PASS: no insecure defaults found.")
