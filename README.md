<div align="center">

# Coordinates

**Always know where you are standing in Factorio.**

[Install](#install) · [Set up](#set-up) · [What's new](changelog.txt) · [Report a problem](../../issues)

</div>

Are you lining up a rail network, or trying to tell a friend exactly where the biters broke through? This Factorio mod keeps your x and y position at the top of the screen, so you never have to guess.

<p align="center">
<img src="docs/images/position.png" width="860" alt="A drawing of a small factory seen from above. The player stands on a highlighted tile, and the top left corner reads x=10 y=-21.">
</p>

- **Always there.** Plain text in the corner, with no window to open.
- **As exact as you like.** Whole tiles, or up to 4 decimal places.
- **Knows where in space you are.** It can add the name of your planet or space platform.
- **Made for multiplayer.** Everyone sees their own position and picks their own options.
- **With or without Space Age.** It's the same download for both.
- **Easy to read.** It's a small mod in plain Lua, with comments that explain each part.

The pictures on this page are drawings, not game screenshots. The text in them comes from running the mod's own code.

## Install

1. Download [coordinates_2.0.0.zip](../../raw/HEAD/downloads/coordinates_2.0.0.zip). Don't unzip it.
2. Put it in Factorio's `mods` folder:

   | System | Folder |
   | --- | --- |
   | Windows | `%appdata%\Factorio\mods` |
   | macOS | `~/Library/Application Support/factorio/mods` |
   | Linux | `~/.factorio/mods` |

3. Start Factorio, or restart it if it was open, and load a save.

It's made for Factorio 2.1. It hasn't been tried in the game itself yet, only in a simulation.

## Set up

It works as soon as it's installed. To change what it shows, open *Settings*, then *Mod settings*, then *Per player*.

| Option | What it does | At first |
| --- | --- | --- |
| Decimal places | 0 shows the tile you are standing on. Go up to 4 for more detail. | 0 |
| Show planet or platform | Adds the name of where you are, as z. | Off |
| Keep everything on one line | Untick it to give the planet or platform its own line. | On |

<p align="center">
<img src="docs/images/options.png" width="860" alt="Four examples. As installed: x=10 y=-21. With 2 decimal places: x=10.60 y=-20.40. With the planet shown: x=10 y=-21 z=Nauvis. On two lines on a space platform: x=10 y=-21, then z=Ice Hauler.">
</p>

## Questions

**Do I need Space Age?**
No. Without it, the planet is simply always Nauvis, unless another mod adds more places.

**Why does y go down when I walk north?**
That's how Factorio counts. x grows to the east and y grows to the south.

**What does it show while I look at another planet from the map?**
Where your character really is, not where you're looking.

**Does it work with Factorio 2.0 or older?**
No, version 2.0.0 of this mod is for Factorio 2.1. The [downloads](downloads) folder still has the versions from 2015 and 2016, for Factorio 0.12.

**Where did config.lua go?**
Its options are now in the game's own settings, so updating the mod doesn't reset them.

## What has been tested

Claude has run the mod's code in a simulated game, with planets, space platforms and two players. Nobody has reported trying version 2.0.0 in Factorio itself yet.

[See the full chart](docs/testing.md) of what has been tested, how, and by whom.

## More

- [What changed in each version](changelog.txt)
- [How it works, and how to change it](docs/development.md)

Something wrong, or an idea? [Open an issue](../../issues). Coordinates is written with the help of AI and tested in a simulated game. Thanks to Skuzzzy for contributing to version 1.1.0.

## Trademark

Coordinates is a mod made by a fan. It is not affiliated with or endorsed by Wube Software, who make [Factorio](https://factorio.com).

## License

[GPLv2](LICENSE)
