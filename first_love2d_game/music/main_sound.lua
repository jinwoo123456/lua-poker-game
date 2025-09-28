-- bgm.lua
local m = {}

m.bgm = nil

function m.load()
    m.bgm = love.audio.newSource("OCT_26_2018_Harmorx2_Warplanets_game_loop_harmorX3_Space_scene_music.ogg", "stream")
    m.bgm:setLooping(true)
    love.audio.play(m.bgm)
end

function m.update(dt)
end

function m.draw()
    love.graphics.print("Background music is playing...", 50, 50)
end

return m
