"""Shared helpers for offline synthetic fixtures."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


SCHEMA = load("schema/ledger.schema.json")
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
VERDICTS = {
    value for value in SCHEMA["properties"]["assessments"]["items"]["properties"]["verdict"]["enum"]
    if value is not None
}
URL_LINE = re.compile(r"\A---\nurl: (https://[^\s]+)\n---\n")


def synthetic_url(url):
    parsed = urlsplit(url)
    host = parsed.hostname or ""
    return parsed.scheme == "https" and not parsed.username and (
        host.endswith(".invalid")
        or re.fullmatch(r"(?:[a-z0-9-]+\.)*example\.(?:com|org|net)", host)
    )


def case_paths():
    return sorted(path for path in (ROOT / "evals/cases").iterdir() if path.is_dir())


def source_urls(case):
    urls = set()
    for path in sorted((case / "sources").iterdir()):
        if not path.is_file() or path.is_symlink() or path.suffix not in {".md", ".html"}:
            raise ValueError(f"Unexpected source path: {path}")
        content = path.read_text(encoding="utf-8")
        match = URL_LINE.match(content)
        if not match or not synthetic_url(match[1]) or match[1] in urls:
            raise ValueError(f"Missing, duplicate or non-synthetic URL: {path}")
        urls.add(match[1])
    if not urls:
        raise ValueError(f"No source files in {case}")
    return urls


def brief_claim(case):
    lines = (case / "brief.md").read_text(encoding="utf-8").splitlines()
    claim, = [line[2:] for line in lines if line.startswith("> ")]
    return claim
