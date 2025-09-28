---@diagnostic disable: undefined-global

local mod = require("mod")
local tove = require "tove"
local music = require("music.main_sound")

-- -- Optional SVG demo (only if the asset exists)
-- local graphics
-- if love.filesystem.getInfo("assets/rabbit.svg") then
-- 	local svgData = love.filesystem.read("assets/rabbit.svg")
-- 	graphics = tove.newGraphics(svgData, 200)
-- 	graphics:setDisplay("mesh", 200)
-- end

-- Load card images from PNG set (Playing Cards)
local card_images = {}
local CARD_SCALE = 0.2 -- 카드 배율(작게: 0.5, 더 작게: 0.3 등)

-- Shake effect settings
local CARD_COLS = 13
local CARD_PADDING = 10
local SHAKE_DURATION = 0.25
local SHAKE_AMPLITUDE = 6

local elapsed = 0
local shakeTimers = {}
local shakePhase = {}

local function getGridMetrics()
	if not card_images[1] then return 0, 0, 0, 0 end
	local iw, ih = card_images[1]:getDimensions()
	local xSpacing = iw * CARD_SCALE + CARD_PADDING
	local ySpacing = ih * CARD_SCALE + CARD_PADDING
	return iw, ih, xSpacing, ySpacing
end

local function getCardIndexAt(x, y)
	if #card_images == 0 then return nil end
	local iw, ih, xSpacing, ySpacing = getGridMetrics()
	if xSpacing == 0 or ySpacing == 0 then return nil end
	local col = math.floor(x / xSpacing)
	local row = math.floor(y / ySpacing)
	if col < 0 or col >= CARD_COLS or row < 0 then return nil end
	local idx = row * CARD_COLS + col + 1
	if idx < 1 or idx > #card_images then return nil end
	local x0 = col * xSpacing
	local y0 = row * ySpacing
	if x >= x0 and x <= x0 + iw * CARD_SCALE and y >= y0 and y <= y0 + ih * CARD_SCALE then
		return idx
	end
	return nil
end

function love.load()
      love.window.setMode(1280  , 720, { resizable = true, highdpi = true })

	local base = "statics/images/Playing Cards/PNG-cards-1.3/"
	local suits = {"clubs", "diamonds", "hearts", "spades"}
	local ranks = {"ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"}

	local i = 1
	for _, s in ipairs(suits) do
		for _, r in ipairs(ranks) do
			local path = string.format("%s%s_of_%s.png", base, r, s)
			card_images[i] = love.graphics.newImage(path)
			i = i + 1
		end
	end
end

function love.update(dt)
	elapsed = elapsed + dt
	for i = 1, #card_images do
		if shakeTimers[i] and shakeTimers[i] > 0 then
			shakeTimers[i] = math.max(0, shakeTimers[i] - dt)
		end
	end
end

function love.mousepressed(x, y, button)
	if button ~= 1 then return end
	local idx = getCardIndexAt(x, y)
	if idx then
		shakeTimers[idx] = SHAKE_DURATION
		if not shakePhase[idx] then shakePhase[idx] = math.random() * math.pi * 2 end
	end
end

function love.touchpressed(id, x, y, dx, dy, pressure)
	local idx = getCardIndexAt(x, y)
	if idx then
		shakeTimers[idx] = SHAKE_DURATION
		if not shakePhase[idx] then shakePhase[idx] = math.random() * math.pi * 2 end
	end
end

function love.draw()
	-- Draw the 52 cards in a 13 x 4 grid (scaled) with shake effect
	local cols = CARD_COLS
	local iw, ih, xSpacing, ySpacing = getGridMetrics()
	for i, img in ipairs(card_images) do
		local col = (i - 1) % cols
		local row = math.floor((i - 1) / cols)
		local x0 = col * xSpacing
		local y0 = row * ySpacing

		local ox, oy = 0, 0
		local t = shakeTimers[i] or 0
		if t > 0 then
			local k = t / SHAKE_DURATION -- 1..0
			local amp = SHAKE_AMPLITUDE * k
			local ph = shakePhase[i] or 0
			ox = amp * math.sin(elapsed * 40 + ph)
			oy = amp * math.cos(elapsed * 36 + ph * 1.7)
		end

		love.graphics.draw(img, x0 + ox, y0 + oy, 0, CARD_SCALE, CARD_SCALE)
	end

	-- Optionally draw SVG at mouse position if available
	if graphics then
		local x, y = love.mouse.getPosition()
		graphics:draw(x, y)
	end
end
