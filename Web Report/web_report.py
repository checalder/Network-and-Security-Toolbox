# Review a small sample of the kinds of findings in a web scan report.
# These are fictional findings for a lab application.
findings = [
    ("High", "SQL injection", "/search", "Use parameterized queries."),
    ("High", "Cross-site scripting", "/comments", "Escape output for its HTML context."),
    ("Low", "Missing anti-framing header", "/", "Set a Content-Security-Policy frame-ancestors directive."),
]

# Print higher-priority findings first so they can be reviewed and fixed.
priority = {"High": 0, "Medium": 1, "Low": 2}
for severity, issue, path, fix in sorted(findings, key=lambda finding: priority[finding[0]]):
    print(f"{severity}: {issue} at {path}")
    print(f"Suggested fix: {fix}\n")

print(f"Findings to review: {len(findings)}")
