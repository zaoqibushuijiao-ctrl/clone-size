"""Core logic for clone-size: how big is this repo before you clone it?

Pure standard library, zero dependencies. Data comes from the GitHub
REST API: ``GET /repos/{owner}/{repo}`` (its ``size`` field is in KB
and is an approximate value) and ``GET /repos/{owner}/{repo}/languages``
(byte counts per language).
"""

from __future__ import annotations

import json
import re
import urllib.request
from dataclasses import dataclass, field

API_ROOT = "https://api.github.com"

# Size tiers, in KB (the unit GitHub's `size` field uses).
# <1 MB tiny, <10 MB small, <100 MB medium, <500 MB large, else huge.
TIERS = [
    ("tiny", 1 * 1024),
    ("small", 10 * 1024),
    ("medium", 100 * 1024),
    ("large", 500 * 1024),
    ("huge", None),
]


def parse_repo_ref(ref: str) -> tuple[str, str]:
    """Parse ``owner/repo`` or a full GitHub URL into (owner, repo).

    Accepts e.g. ``psf/black``, ``https://github.com/psf/black``,
    ``https://github.com/psf/black.git``, ``git@github.com:psf/black.git``.
    Raises ValueError for anything else.
    """
    text = ref.strip()
    text = re.sub(r"^git@github\.com:", "", text)
    text = re.sub(r"^(?:https?|ssh|git)://(?:git@)?(?:www\.)?github\.com/", "", text)
    text = text.split("?", 1)[0].split("#", 1)[0]
    text = text.strip("/")
    if text.endswith(".git"):
        text = text[:-4]
    parts = text.split("/")
    if len(parts) < 2 or not parts[0] or not parts[1]:
        raise ValueError(f"cannot parse repo reference: {ref!r} (expected owner/repo or a GitHub URL)")
    owner, repo = parts[0], parts[1]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", owner) or not re.fullmatch(r"[A-Za-z0-9_.-]+", repo):
        raise ValueError(f"cannot parse repo reference: {ref!r}")
    return owner, repo


def classify_size(size_kb: int) -> str:
    """Return the size tier: tiny / small / medium / large / huge."""
    if size_kb < 0:
        raise ValueError("size_kb must be >= 0")
    for name, limit_kb in TIERS:
        if limit_kb is None or size_kb < limit_kb:
            return name
    return "huge"  # pragma: no cover - TIERS ends with None


def format_size(size_kb: int) -> str:
    """Human-readable size from KB, e.g. 512 -> '512 KB', 8432 -> '8.2 MB'."""
    if size_kb < 1024:
        return f"{size_kb} KB"
    mb = size_kb / 1024
    if mb < 1024:
        return f"{mb:.1f} MB" if mb < 100 else f"{mb:.0f} MB"
    return f"{mb / 1024:.2f} GB"


def language_shares(languages: dict[str, int]) -> list[dict]:
    """Language byte counts -> sorted shares with percentages.

    Returns [{"name": ..., "bytes": ..., "percent": ...}, ...] sorted by
    bytes descending. Empty / all-zero input returns [].
    """
    total = sum(v for v in languages.values() if v > 0)
    if total <= 0:
        return []
    shares = [
        {"name": name, "bytes": count, "percent": round(count / total * 100, 1)}
        for name, count in languages.items()
        if count > 0
    ]
    shares.sort(key=lambda item: item["bytes"], reverse=True)
    return shares


@dataclass
class RepoData:
    full_name: str
    description: str = ""
    stars: int = 0
    forks: int = 0
    size_kb: int = 0
    languages: dict[str, int] = field(default_factory=dict)
    default_branch: str = "main"
    html_url: str = ""


@dataclass
class Report:
    repo: str
    description: str
    stars: int
    forks: int
    size_kb: int
    size_human: str
    tier: str
    languages: list[dict]
    shallow_clone: str
    full_clone: str

    def to_dict(self) -> dict:
        return {
            "repo": self.repo,
            "description": self.description,
            "stars": self.stars,
            "forks": self.forks,
            "size_kb": self.size_kb,
            "size_human": self.size_human,
            "size_note": "GitHub API `size` field, in KB, approximate",
            "tier": self.tier,
            "languages": self.languages,
            "shallow_clone": self.shallow_clone,
            "full_clone": self.full_clone,
        }


def analyze(data: RepoData) -> Report:
    url = data.html_url or f"https://github.com/{data.full_name}"
    return Report(
        repo=data.full_name,
        description=data.description or "",
        stars=data.stars,
        forks=data.forks,
        size_kb=data.size_kb,
        size_human=format_size(data.size_kb),
        tier=classify_size(data.size_kb),
        languages=language_shares(data.languages),
        shallow_clone=f"git clone --depth 1 {url}.git",
        full_clone=f"git clone {url}.git",
    )


def _api_get(path: str, token: str | None = None) -> dict:
    request = urllib.request.Request(
        API_ROOT + path,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "clone-size",
            **({"Authorization": f"Bearer {token}"} if token else {}),
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_repo(owner: str, repo: str, token: str | None = None) -> RepoData:
    """Fetch repo metadata + languages from the GitHub public API."""
    meta = _api_get(f"/repos/{owner}/{repo}", token)
    languages = _api_get(f"/repos/{owner}/{repo}/languages", token)
    return RepoData(
        full_name=meta.get("full_name", f"{owner}/{repo}"),
        description=meta.get("description") or "",
        stars=meta.get("stargazers_count", 0),
        forks=meta.get("forks_count", 0),
        size_kb=meta.get("size", 0),
        languages=languages if isinstance(languages, dict) else {},
        default_branch=meta.get("default_branch", "main"),
        html_url=meta.get("html_url", f"https://github.com/{owner}/{repo}"),
    )
