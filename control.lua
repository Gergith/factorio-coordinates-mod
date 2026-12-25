-- This file runs while a game is being played.
-- "local" keeps a name private to this file, so nothing else can overwrite it.

-- Factorio runs 60 ticks a second, so every 6 ticks is 10 updates a second.
local TICKS_BETWEEN_UPDATES = 6

-- Turns a position into text such as "x=10 y=-21".
local function format_position(position, decimals)
  if decimals == 0 then
    -- math.floor rounds down, which gives the tile the player is standing on.
    return string.format("x=%d y=%d", math.floor(position.x), math.floor(position.y))
  end

  -- ".." joins text. With decimals = 2 this makes the pattern "x=%.2f y=%.2f",
  -- and "%.2f" means "a number with 2 decimal places".
  local number = "%." .. decimals .. "f"
  return string.format("x=" .. number .. " y=" .. number, position.x, position.y)
end

-- Finds the name to show for a surface (a planet, a space platform, and so on).
-- Without Space Age there are no platforms, so .platform is nil (Lua's word for
-- "nothing"). An "if" treats nil as false and moves on.
local function surface_name(surface)
  if surface.platform then
    return surface.platform.name
  end
  if surface.planet then
    return surface.planet.prototype.localised_name
  end
  -- "or" picks the first one that exists. Surfaces made by mods end up here.
  return surface.localised_name or surface.name
end

-- Returns this player's display, and creates it the first time.
-- The names start with "coordinates_" so they can't clash with other mods, or with
-- names Factorio already uses on its own elements, such as "position".
local function get_display(player)
  local display = player.gui.top.coordinates_display
  if not display then
    display = player.gui.top.add{type = "flow", name = "coordinates_display", direction = "vertical"}
    display.add{type = "label", name = "coordinates_position"}
    display.add{type = "label", name = "coordinates_surface"}
  end
  return display
end

local function update_player(player)
  local options = player.mod_settings
  local decimals = options["coordinates-decimals"].value
  local show_surface = options["coordinates-show-surface"].value
  local single_line = options["coordinates-single-line"].value

  local display = get_display(player)

  -- physical_position is where the player really is. It still works without a
  -- character, and while looking at another planet from the map.
  local position_text = format_position(player.physical_position, decimals)

  -- A table that starts with "" tells Factorio to join the pieces together.
  -- Planet names need this because the game translates them for each player.
  local surface_text = {"", "z=", surface_name(player.physical_surface)}

  if show_surface and single_line then
    display.coordinates_position.caption = {"", position_text, " ", surface_text}
  else
    display.coordinates_position.caption = position_text
  end

  -- The second line is only needed when the surface has a line of its own.
  display.coordinates_surface.caption = surface_text
  display.coordinates_surface.visible = show_surface and not single_line
end

-- Ask Factorio to run this function every few ticks.
script.on_nth_tick(TICKS_BETWEEN_UPDATES, function()
  -- "_" is the usual name for a value we don't need (here, the player's number).
  for _, player in pairs(game.connected_players) do
    update_player(player)
  end
end)
