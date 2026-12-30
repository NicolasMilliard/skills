"""Report Snyk Agent Scan 0.5.x results for skills touched by a pull request."""

import html
import json
import os
import subprocess
from pathlib import Path


def report(skill, status, message, *, warning=True):
    # Use plain text in annotations and inert, escaped HTML in the job summary.
    label = f"{skill} — {status}"
    if warning:
        data = f"{label}: {message}"
        print("::warning::" + data.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A"))
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
        print(f"<p><strong>{html.escape(label)}</strong> {html.escape(message)}</p>", file=summary)


def scan(skill):
    manifest = skill / "SKILL.md"
    if not os.path.lexists(skill):
        report(skill, "Removed", "No current files to scan.", warning=False)
        return
    if skill.resolve() != skill.absolute() or any(p.is_symlink() for p in skill.rglob("*")):
        report(skill, "Scan incomplete", "The skill contains a symbolic link.")
        return
    if not manifest.is_file():
        report(skill, "Scan incomplete", "Missing SKILL.md.")
        return
    if not os.environ.get("SNYK_TOKEN"):
        report(skill, "Scan unavailable", "SNYK_TOKEN was not provided to this pull request.")
        return

    result = subprocess.run(
        ["snyk-agent-scan", "--json", str(manifest.resolve())],
        cwd=os.environ["RUNNER_TEMP"], capture_output=True, timeout=180, check=False,
    )
    if result.returncode:
        report(skill, "Scanner error", f"CLI exited with status {result.returncode}.")
        return
    # In JSON mode a successful process can still report analysis or inspection errors.
    (entry,) = json.loads(result.stdout).values()
    findings = entry["issues"]
    if not isinstance(findings, list):
        raise TypeError("Expected issues to be a list")
    for issue in findings:
        report(skill, f"Finding {issue['code']}", issue["message"])
    servers = entry["servers"] or []
    for item in [entry, *servers]:
        error = item.get("error")
        if error:
            report(skill, "Scanner error", error.get("category") or "Inspection or analysis failed.")
    if not servers:
        report(skill, "Scan incomplete", "No skill was inspected.")
    elif not findings and not any(item.get("error") for item in [entry, *servers]):
        report(skill, "Scanned", "No findings.", warning=False)


def main():
    changed = subprocess.check_output([
        "git", "diff", "--name-only", "--no-renames", "-z",
        os.environ["BASE_SHA"] + "...HEAD", "--", "skills/",
    ])
    skills = set()
    for name in os.fsdecode(changed).split("\0"):
        parts = Path(name).parts
        if len(parts) >= 3:
            skills.add(Path(*parts[:2]))
    for skill in sorted(skills):
        try:
            scan(skill)
        except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.TimeoutExpired) as exc:
            report(skill, "Scanner error", f"Could not complete the scan or read its report ({type(exc).__name__}).")


if __name__ == "__main__":
    main()
