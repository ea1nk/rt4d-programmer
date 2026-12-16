---
name: rt4d-fork-workflow
description: How to develop, test, screenshot and release RT4D CPS Editor (fork of F4JCF/rt4d-programmer) and its web port rt4d-web-programmer. Use when changing the desktop app, its translations, the CI/release workflow, the README/LEEME, or the web version.
---

# RT4D CPS Editor — working notes

## Repos and rules
- Desktop: `ea1nk/rt4d-programmer` (PySide6, package `rt4dprog`). Fork and derivative work of `F4JCF/rt4d-programmer`; **from v1.0 nothing more is pushed to F4JCF**. The only upstream contact is PR #1, whose head branch `feature/macos` is frozen at `124fb67` (language manager + macOS build only). Never push to that branch; work on `main`.
- Web: `ea1nk/rt4d-web-programmer` (private). Static ES modules + Web Serial, no build. Tests: `npm test` (Node ≥ 20, no dependencies). Pluggable tabs live in `js/features/*` (registry in `js/features.js`, shared `ctx` in `app.js`). Comments, test names and commits in **English or Spanish** (never French).
- Licenses: GPL-3.0; keep F4JCF's copyright in NOTICE, Dual Tachyon (Apache-2.0) attribution, and the third-party table in README/LEEME. Names of the original project ("RT4D Programmer de F4JCF", "[RT4D Programmer](…F4JCF…)") must stay when renaming.

## Environment
- No PySide6/pytest installed by default. Make a venv in the scratchpad: `python3 -m venv venv && venv/bin/pip install -r requirements.txt pytest pyyaml`.
- Tests: `QT_QPA_PLATFORM=offscreen venv/bin/python -m pytest -q tests` (expect ~86 passed, 4 skipped).
- The `gh` token the user pasted is read-only for this purpose: **it cannot** create repos, open PRs on other repos, cancel/re-run workflow runs, or edit releases (403 each time). Use the Chrome tools with the user's logged-in session for those. `git push` works through the user's own credentials. Never store or echo tokens.

## i18n gotchas (desktop)
- UI source strings are **French** and are the translation keys (`tr("texte français")`, `N_()`), values in `rt4dprog/lang/{en,es,it,de}.json`. Changing a French string means changing the key **and** value in all four files. Rewrite the JSON with `json.dumps(d, ensure_ascii=False, indent=1)` (+ trailing newline if the original had one) or the diff explodes. `python tools/i18n_keys.py` lists missing keys (42 pre-existing "missing" radio-menu labels are normal).
- Radio's own menus, key functions and startup-menu fields must always be English: use `i18n.tr_en()` (reads `en.json` regardless of the UI language), not `tr()`.
- Settings: always `rt4dprog.settings.app_settings()` (org `EA1NK`, app `RT4D-CPS-Editor`); it imports the old `F4JCF/RT4D-Programmer` settings once, guarded by a marker key. Do not rely on `QSettings.allKeys()` being empty: on macOS it includes system-wide keys (use `setFallbacksEnabled(False)` + a marker).
- Update links all derive from `REPO` in `updates.py`/`updater.py` (must be `ea1nk/rt4d-programmer`); `tests/test_update_repo.py` guards it.
- Nextcloud backup is intentionally off (`backup.AVAILABLE = False`, no menu entry). DMR address book: no France-only preset, no default country.

## Screenshots for the docs
Offscreen Qt can render the real window: build a demo `StockCodeplug` (blank image + `ALL_CALL` at `A_CONTACT`), fill generic channels/contacts/zones and the radio/startup/key values (otherwise tabs show "Unknown value (255)"), `MainWindow.load_codeplug(cp, None)`, then `w.tabs.setCurrentWidget(tab); w.grab().save(...)`. Call `i18n.load("en"|"es")` **before** importing `rt4dprog.gui`. Output in `docs/screenshots/{en,es}/`.

## Release process (desktop)
1. Bump `__version__` in `rt4dprog/__init__.py` (tag becomes `v<version>`; updater parses dotted ints, `1.0` works).
2. Push to `main`. CI (`.github/workflows/build.yml`) runs tests, builds Windows/Linux/macOS, and the `release` job creates the tag + release **only if all three builds succeed** and the release does not exist yet.
3. **Release notes = the last commit message on `main`**: write it in English, then a line `---`, then Spanish (never French). The workflow adds bilingual "Downloads / Descargas".
4. The macOS runner is often queued for 10–15 min and then cancelled ("job was not acquired"): re-run failed jobs from the Actions page (browser). Push a new commit only after cancelling the old run, otherwise the old run may publish first with stale notes.
5. Installer identity: `AppId` GUID in `installer.iss` is unique to this fork; executables are `RT4D-CPS-Editor*`.
6. Verify afterwards: `gh release view vX.Y -R ea1nk/rt4d-programmer --json assets,body`.

## Web version notes
- Protocol port: `js/protocol.js` (NormalLink, BootLink), transport `js/transport.js` (Web Serial, DTR low for bootloader), `js/ops.js` (detect format, read/write, backup), formats in `js/formats/`.
- Node tests use `tests/fake-radio.mjs`. **Never `assert.deepEqual` on 1 MB typed arrays** (hangs ~30 s): use `Buffer.compare(a, b) === 0`.
- Only simulated-radio tests exist; anything touching a real RT-4D is untested. Keep the "experimental" notice.
