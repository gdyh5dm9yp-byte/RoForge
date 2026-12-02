-- Intentionally problematic examples for the prototype checks.
local Config = require(script.Parent.Config)
local Other = require("Shared/Other")
local Players = game.GetService("Players")
if 1 != 2 && true then
    print("Fix the operators above")
end
while true do
    local objects = workspace:GetDescendants()
    wait(1)
end
