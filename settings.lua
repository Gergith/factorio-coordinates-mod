-- Factorio reads this file while it starts up. Each entry becomes an option in
-- Settings > Mod settings > Per player.
-- The names and tooltips players see are in locale/en/coordinates.cfg.

data:extend({
  {
    type = "int-setting",               -- a whole number
    name = "coordinates-decimals",
    setting_type = "runtime-per-user",  -- each player has their own value
    default_value = 0,
    minimum_value = 0,
    maximum_value = 4,
    order = "a"                         -- "order" sorts the list in the menu
  },
  {
    type = "bool-setting",              -- true or false, shown as a checkbox
    name = "coordinates-show-surface",
    setting_type = "runtime-per-user",
    default_value = false,
    order = "b"
  },
  {
    type = "bool-setting",
    name = "coordinates-single-line",
    setting_type = "runtime-per-user",
    default_value = true,
    order = "c"
  }
})
