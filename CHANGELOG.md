# Changelog

## Unreleased

- Fix parsing of pasted GitHub references with query strings or fragments
  (e.g. `?tab=readme-ov-file`, `#readme`) and `ssh://` / `git://` URLs,
  in both the CLI and the web version.

## 0.1.0 — 2026-12-15

- First release.
- CLI: `clone-size owner/repo` (full GitHub URL also accepted),
  `--lang zh|en`, `--format text|markdown|json`, `--demo` offline sample.
- Size tiers: tiny (<1 MB), small (1–10 MB), medium (10–100 MB),
  large (100–500 MB), huge (500 MB+), based on the GitHub API `size`
  field (KB, approximate — noted in every report).
- Language share breakdown from the GitHub languages API (byte counts).
- Mobile-data / disk-space hint per tier and a ready-to-paste
  shallow-clone command (`git clone --depth 1 ...`).
- `GITHUB_TOKEN` environment variable support to raise the API rate limit.
- Mobile-friendly web version in `docs/index.html` (pure JS, GitHub public API).
- Chinese README and tutorial (`README.zh-CN.md`, `TUTORIAL.zh-CN.md`).
