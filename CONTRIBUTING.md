# Contributing

Issues and pull requests are welcome.

## Ground rules

- **Zero dependencies.** Standard-library Python only (>= 3.10), and the
  web version in `docs/index.html` is plain HTML/CSS/JS with no build step.
- **No fake data.** Reports must come from the GitHub API (or the clearly
  labeled `--demo` sample). The API `size` field is in KB and approximate —
  keep that note in the output.
- **Chinese and English stay in sync.** User-facing strings live in
  `clone_size/cli.py` (`TIER_LABEL` / `TIER_HINT` and the render functions);
  update both languages together.

## Run the tests

```bash
python3 -m unittest discover -s tests -v
python3 -m clone_size --demo --lang zh
```

Tests are offline (no API calls) and use `unittest`. Please add a test for
any new parsing, tier, or formatting behavior.

## Good first contributions

- More size signals (e.g. release asset sizes) with honest caveats
- Translations of the tier hints
- Web-version polish (dark mode, shareable `?repo=` links)
