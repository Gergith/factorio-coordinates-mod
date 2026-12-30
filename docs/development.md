# How Coordinates works and how to change it

## How it works

| File | What it is for |
| --- | --- |
| `info.json` | Name, version and the Factorio version it supports |
| `settings.lua` | The options. Factorio reads it while starting |
| `control.lua` | The mod itself. It runs during play |
| `locale/en/coordinates.cfg` | The words players see in the options |
| `CHANGELOG.md` | What's new, for GitHub |
| `changelog.txt` | The same list for Factorio, which shows it in the game. `docs/package.py` makes it from `CHANGELOG.md`, in [this exact format](https://lua-api.factorio.com/latest/auxiliary/changelog-format.html) |

New to Lua? Start at the bottom of `control.lua`. Ten times a second it calls `update_player` for each player, and that uses the small functions above it. The comments explain the Lua as you go.

Useful pages: [Factorio's Lua API](https://lua-api.factorio.com/latest/) and [mod settings](https://wiki.factorio.com/Tutorial:Mod_settings).

## Try your changes

Copy the repository into Factorio's `mods` folder as a folder named `coordinates`, then restart the game. Remove the zip while you do this.

You can also check the logic without the game. This needs Python:

```
pip install lupa
python tests/simulate.py
```

## Release a version

1. Change `version` in `info.json`, add that version at the top of `CHANGELOG.md`, and update the download link in the README.
2. Run `python docs/package.py` to make `changelog.txt` and the zip in `downloads`.
3. Run `pip install playwright`, then `python docs/screenshots/make.py`. It redraws the README pictures, which show the version.
4. Update [testing.md](testing.md) with anything newly tested.
5. Run `python tests/simulate.py`. It fails if any of these is behind.
6. Push it all to `master` together.

`.github/workflows/release.yml` then publishes the version on the Releases page, with its part of the changelog and the zip. It skips a version that is already out, so a fix always needs a new version number.
