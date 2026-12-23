"""Offline checks for the toolkit. Run with python3 tests/check_release.py."""

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = Path("plugins/optise-helix-aeo-toolkit")
SKILLS = PLUGIN / "skills"
README = Path("README.md")
SCOPED = {"aeo-tracker", "bluf-writer", "eu-trust-centre", "fitq-audit", "prompt-pack-builder"}


def skill(name):
    return SKILLS / f"optise-helix-{name}/SKILL.md"


# Exact fragments, once per file. Line numbers refer to the reviewed base.
# .gitignore:15 is a configuration comment outside the Markdown and JSON scan.
ALLOW = {
    Path(".gitignore"): ["# Secrets (defense in depth - never commit these)"],  # 15
    README: ["(10 verification rules - shared across all skills)"],  # 87, tree
    PLUGIN / "references/plugin-specific-rules.md": ["## Plugin Rule N — [Short title]"],  # 56
    skill("aeo-tracker"): [
        "your citations - avg of competitor citations",  # 157
        "(your citation count) - (avg of competitor 1 and competitor 2 citation counts)",  # 282
        "(your citations) - avg(competitor citations)",  # 384
    ],
    skill("aeo-tracker").parent / "references/tracker-rubric.md": [
        "Delta = (your citation count) - (avg of competitor citation counts)",  # 75
        '"Measuring AI Search Visibility — The 3 KPIs That Matter"',  # 4
    ],
    skill("eu-trust-centre").parent / "references/eu-buyer-questions.md": [
        '"Winning AI Search in Europe — The questions EU buyers ask AI engines about your tool"',  # 4
        "| NIS2 | [User to add: applicable / not applicable] | — |",  # 162, empty cell
    ],
    skill("eu-trust-centre"): [
        "[BLUF - 40-60 words]",  # 215
        "[same format — note: Q8 moved up per Answer Assembly Rule]",  # 229
    ],
    PLUGIN / "references/operating-principles.md": [
        "`[URL UNVERIFIED — fetched returned {status}]`",  # 51
        "`[ASSUMED SLUG — verify on {brand}.com/sitemap or replace with actual URL]`",  # 54
        "`[Tier 4 — directional only, not authoritative]`",  # 72
        "`[CLAIM SUPPORTED ONLY BY TIER 4 SOURCES — verify independently before publishing]`",  # 77
        "`[USER-CONFIRMED · awaiting input — does support staff in Chennai access EU data?]`",  # 195
        "- {claim} — {reason verification failed}",  # 272
        '"Expect Grade C–D for the first measurement."',  # 172
        '"Expect Grade C–D for the first measurement"',  # 181
    ],
    skill("fitq-audit"): [
        '`fetch_status != "ok"`',  # 162, comparison operator
        "## FITq™ Score: [N]/100 — Grade [A-F]",  # 240
        "### Fix 1 — [name] [+N points] [ship this week]",  # 251
    ],
    skill("fitq-audit").parent / "references/common-fixes.md": [
        "<h1>[Brand] — IT Service Management</h1>",  # 79
        "[BLUF — 40-60 words]",  # 113
    ],
    skill("prompt-pack-builder"): ["1. **[Prompt]** — [page type] — [why this is #1]"],  # 205
    skill("race-audit"): ["## RACE™ Score: [N]/100 — Grade [A-F]"],  # 216
}
# Shared inline code in all six skills (base lines 50, 54, 51, 60, 49, 48).
for name in SCOPED | {"race-audit"}:
    ALLOW.setdefault(skill(name), []).append("`[Tier 4 — directional only, not authoritative]`")


def parse_header(text):
    """Parse the repository's YAML subset, rejecting unsupported syntax."""
    match = re.match(
        r'---\nname: ([a-z0-9-]+)\ndescription: >\n'
        r'((?:  [^\s][^\n]*\n)+)'
        r'license: ([a-zA-Z0-9-]+)\nmetadata:\n'
        r'  authors: ("[^\n]*")\n  version: ("[^\n]*")\n---\n',
        text,
    )
    if not match or re.search(r'[\x00-\x08\x0b-\x1f\x7f]', match[0]):
        raise ValueError("invalid or unsupported YAML frontmatter")
    name, body, _, authors, version = match.groups()
    json.loads(authors)
    # The '>' scalar folds ordinary lines to spaces and clips to one final newline.
    description = " ".join(line[2:] for line in body.splitlines()) + "\n"
    return name, description, json.loads(version)


def json_blocks(text):
    """Read complete fences, ignoring literal JSON markers in Markdown templates."""
    lines = iter(enumerate(text.splitlines(), 1))
    for start, line in lines:
        opening = re.fullmatch(r"(> )? {0,3}(`{3,}|~{3,})\s*([\w+-]+).*", line)
        if not opening:
            continue
        quote, fence, language = opening.groups()
        closing = re.compile(rf" {{0,3}}{fence[0]}{{{len(fence)},}}\s*")
        body = []
        for _, line in lines:
            if quote:
                line = line.removeprefix(quote)
            if closing.fullmatch(line):
                break
            body.append(line)
        else:
            raise ValueError(f"unclosed fence at line {start}")
        if language.lower() == "json":
            yield start, "\n".join(body)


def punctuation(path, text):
    for fragment in ALLOW.get(path, ()):
        text = text.replace(fragment, "_", 1)
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        # Ignore list markers, including those inside block quotes.
        line = re.sub(r"^\s*(?:>\s*)*", "", line)
        hits.extend([n] * len(re.findall(r"[—–!]|(?<=\S)\s+-\s+(?=\S)", line)))
    return hits


def main():
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "*.md", "*.json"], cwd=ROOT
    ).decode().split("\0")
    files = {Path(p): (ROOT / p).read_text(encoding="utf-8") for p in tracked if p}
    results = {}

    def check(group, ok, detail):
        results.setdefault(group, []).append(ok)
        if not ok:
            print(f"FAIL {group} {detail}")

    headers = {}
    blocks = 0
    total_hits = 0
    for path, text in files.items():
        hits = punctuation(path, text)
        total_hits += len(hits)
        check("punctuation", not hits, f"{path} ({len(hits)} hits, lines {sorted(set(hits))})")
        if path.name != "SKILL.md":
            continue
        try:
            name, description, version = parse_header(text)
            headers[path] = description, version
            check("frontmatter", name == path.parent.name and len(description) < 1024,
                  f"{path}: name {name}, description length {len(description)}")
        except ValueError as error:
            check("frontmatter", False, f"{path}: {error}")
        for start, body in json_blocks(text):
            blocks += 1
            try:
                json.loads(body)
            except ValueError as error:
                check("JSON", False, f"{path}:{start}: {error}")
            else:
                check("JSON", True, path)

    check("inventory", len(headers) == 6 and blocks == 14,
          f"found {len(headers)} headers and {blocks} JSON blocks")
    for name in sorted(SCOPED):
        description, _ = headers.get(skill(name), ("", ""))
        check("exclusions", bool(re.search(r"\bNot for [^.]+\.\n\Z", description)), name)

    for source, number, target in [
        (skill("race-audit"), 129, "../optise-helix-fitq-audit/SKILL.md"),
        (README, 147, str(PLUGIN / "references/operating-principles.md")),
    ]:
        line = files[source].splitlines()[number - 1]
        check("paths", f"`{target}`" in line and (ROOT / source.parent / target).is_file(),
              f"{source}:{number} expected {target}")

    plugin = json.loads(files[PLUGIN / ".claude-plugin/plugin.json"])["version"]
    line = files[README].splitlines()[36]
    versions = re.search(r"\bplugin ([0-9.]+), skills ([0-9.]+)\b", line)
    check("versions", bool(versions and versions[1] == plugin and len(headers) == 6
                           and all(v == versions[2] for _, v in headers.values())),
          f"README.md:37 {line}")

    print(f"Punctuation hits outside allowlist: {total_hits}")
    for group, checks in results.items():
        print(f"{group}: {sum(checks)}/{len(checks)} passed")
    checks = [ok for group in results.values() for ok in group]
    print(f"Total: {sum(checks)}/{len(checks)} passed, {checks.count(False)} failed")
    return int(not all(checks))


if __name__ == "__main__":
    raise SystemExit(main())
