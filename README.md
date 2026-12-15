# clone-size

**How big is this GitHub repo before you clone it?**

You found a cool project. Before you burn mobile data or fill a nearly-full
disk, check its size: `clone-size` queries the GitHub API and tells you the
approximate repo size, a plain-language size tier, the language mix, a
mobile-data / disk-space hint, and the shallow-clone command to use instead
of downloading the entire history.

- 🌐 **Web version (phone-friendly, no install):**
  https://zaoqibushuijiao-ctrl.github.io/clone-size/
- 📖 **Chinese tutorial:** [TUTORIAL.zh-CN.md](TUTORIAL.zh-CN.md)
- 🇨🇳 **Chinese README:** [README.zh-CN.md](README.zh-CN.md)

```bash
clone-size psf/black
clone-size https://github.com/psf/black --lang zh
clone-size owner/repo --format markdown
clone-size --demo --lang zh        # offline sample, no API call
```

Example output:

```text
example/demo-tool
  A friendly demo tool (offline sample data, not a real repo)

Size: ~8.2 MB  [small (1-10 MB)]
  (GitHub API `size` field, in KB, approximate; actual clone size varies with compression and history depth)
Stars: 4,200   Forks: 310

Mobile data / disk hint: Fine on mobile data; barely touches your disk.

Languages:
  Python           ###############      71.7%
  ...

Shallow clone (recommended, latest snapshot only):
  git clone --depth 1 https://github.com/example/demo-tool.git
```

## Size tiers

| Tier | Size | Rule of thumb |
|---|---|---|
| `tiny` | < 1 MB | Just clone it |
| `small` | 1–10 MB | Fine on mobile data |
| `medium` | 10–100 MB | Prefer Wi-Fi |
| `large` | 100–500 MB | Wi-Fi + check free disk; shallow clone |
| `huge` | 500 MB+ | Wi-Fi, several GB free, shallow clone |

> ⚠️ The size comes from the GitHub API `size` field, which is in **KB**
> and is an **approximate** value. The actual clone download varies with
> compression, and a shallow clone (`--depth 1`) is usually much smaller
> than a full clone because it skips history.

## Install

Requires Python 3.10+. Zero dependencies (standard library only).

```bash
git clone https://github.com/zaoqibushuijiao-ctrl/clone-size.git
cd clone-size
pip install -e .
# or without installing:
python3 -m clone_size --demo --lang zh
```

## Usage

```bash
clone-size owner/repo                          # text report (English)
clone-size owner/repo --lang zh                # Chinese report
clone-size https://github.com/owner/repo       # full URL works too
clone-size owner/repo --format markdown        # paste into notes/issues
clone-size owner/repo --format json            # for scripts
clone-size --demo                              # offline sample data
```

Unauthenticated GitHub API access allows ~60 requests/hour (each check uses
2 requests). Set a token to raise the limit:

```bash
export GITHUB_TOKEN=ghp_...   # a read-only / public-repo token is enough
clone-size owner/repo
```

## How it works

Two GitHub REST API calls — `GET /repos/{owner}/{repo}` for size/stars and
`GET /repos/{owner}/{repo}/languages` for per-language byte counts — then
deterministic local formatting. No AI key, no account, no tracking.
The web version does the same thing in pure JavaScript from your browser.

## Sister projects

- [should-i-clone](https://zaoqibushuijiao-ctrl.github.io/should-i-clone/) — should YOU clone this repo?
- [still-alive](https://zaoqibushuijiao-ctrl.github.io/still-alive/)
- [api-bill](https://zaoqibushuijiao-ctrl.github.io/api-bill/)
- [readme-doctor](https://zaoqibushuijiao-ctrl.github.io/readme-doctor/)

## Contributing

Issues and PRs welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Run tests with `python3 -m unittest discover -s tests -v`.

## License

MIT © 2026 pei
