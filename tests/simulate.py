"""Runs settings.lua and control.lua against a small stand-in for Factorio.

This checks the mod's logic. It does not prove that Factorio itself will load it.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

import lupa.lua52 as lupa

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs"))
from package import factorio_changelog  # noqa: E402

FAKE_GAME = """
defaults = {}
data = {extend = function(_, list)
  for _, s in pairs(list) do defaults[s.name] = s.default_value end
end}
script = {on_nth_tick = function(n, f) interval, handler = n, f end}

local element
element = function(spec)
  spec.visible = true
  spec.add = function(child)
    -- Plain names such as "position" already mean something on a real element.
    assert(child.name:find("^coordinates_"), "unsafe element name: " .. child.name)
    assert(rawget(spec, child.name) == nil, "added twice: " .. child.name)
    spec[child.name] = element(child)
    return spec[child.name]
  end
  return spec
end

function make_player(x, y, surface, changes)
  local values = {}
  for name, default in pairs(defaults) do
    local value = changes[name]
    if value == nil then value = default end
    values[name] = {value = value}
  end
  return {gui = {top = element({})}, physical_position = {x = x, y = y},
          physical_surface = surface, mod_settings = values}
end

nauvis = {name = "nauvis", planet = {prototype = {localised_name = {"space-location-name.nauvis"}}}}
platform = {name = "platform-1", platform = {name = "Ice Hauler"}}
modded = {name = "factory-floor-1"}

-- Joins a caption the way the game does. Translation keys stay in <angle brackets>.
function show(caption)
  if type(caption) ~= "table" then return tostring(caption) end
  if caption[1] ~= "" then return "<" .. caption[1] .. ">" end
  local text = ""
  for i = 2, #caption do text = text .. show(caption[i]) end
  return text
end
"""

DECIMALS, SURFACE, ONE_LINE = (
    "coordinates-decimals", "coordinates-show-surface", "coordinates-single-line")


def run(*players):
    """Each player is (x, y, surface, options). Returns the lines each one sees."""
    lua = lupa.LuaRuntime()
    lua.execute(FAKE_GAME)
    lua.execute((ROOT / "settings.lua").read_text())
    lua.execute((ROOT / "control.lua").read_text())
    g = lua.globals()
    made = [g.make_player(x, y, g[s], lua.table_from(o)) for x, y, s, o in players]
    g.game = lua.table_from({"connected_players": lua.table_from(made)})
    g.handler()
    g.handler()  # the second run must reuse the display, not add another
    result = []
    for p in made:
        d = p.gui.top.coordinates_display
        lines = [g.show(d.coordinates_position.caption)]
        if d.coordinates_surface.visible:
            lines.append(g.show(d.coordinates_surface.caption))
        result.append(lines)
    return result


def check(name, got, want):
    assert got == want, f"{name}: got {got}, wanted {want}"
    print("ok  ", name)


def main():
    NAUVIS = "z=<space-location-name.nauvis>"
    check("tile", run((10.6, -20.4, "nauvis", {})), [["x=10 y=-21"]])
    check("decimals", run((10.6, -20.4, "nauvis", {DECIMALS: 2})), [["x=10.60 y=-20.40"]])
    check("planet, one line", run((1, 2, "nauvis", {SURFACE: True})), [["x=1 y=2 " + NAUVIS]])
    check("planet, two lines", run((1, 2, "nauvis", {SURFACE: True, ONE_LINE: False})),
          [["x=1 y=2", NAUVIS]])
    check("space platform", run((1, 2, "platform", {SURFACE: True})), [["x=1 y=2 z=Ice Hauler"]])
    check("surface from a mod", run((1, 2, "modded", {SURFACE: True})), [["x=1 y=2 z=factory-floor-1"]])
    check("two players", run((1, 2, "nauvis", {}), (500, 600, "platform", {DECIMALS: 1})),
          [["x=1 y=2"], ["x=500.0 y=600.0"]])

    # The files must agree with each other.
    version = json.loads((ROOT / "info.json").read_text())["version"]
    changelog = (ROOT / "CHANGELOG.md").read_text()
    check("changelog version", re.search(r"^## (.+)$", changelog, re.M).group(1), version)
    check("changelog.txt is up to date", (ROOT / "changelog.txt").read_text(), factorio_changelog(changelog))
    check("testing chart version", f"version {version}." in (ROOT / "docs/testing.md").read_text(), True)
    check("readme version", f"coordinates_{version}.zip" in (ROOT / "README.md").read_text(), True)
    names = re.findall(r'name = "(coordinates-[^"]+)"', (ROOT / "settings.lua").read_text())
    locale = (ROOT / "locale/en/coordinates.cfg").read_text()
    check("every option has a name and tooltip", [locale.count(n + "=") for n in names], [2] * len(names))

    # The zip people install must hold the same files as the repository.
    archive = ROOT / "downloads" / f"coordinates_{version}.zip"
    with zipfile.ZipFile(archive) as z:
        packed = {n.split("/", 1)[1]: z.read(n) for n in z.namelist() if not n.endswith("/")}
    check("zip is up to date", [n for n, b in packed.items() if (ROOT / n).read_bytes() != b], [])
    check("zip has the mod", {"info.json", "settings.lua", "control.lua", "locale/en/coordinates.cfg"} <= set(packed), True)
    pictures = json.loads((ROOT / "docs/images/versions.json").read_text())
    check("pictures version", pictures["coordinates"], version)


if __name__ == "__main__":
    main()
