-- mod.lua 파일의 내용이 다음과 같다고 가정해 봅시다.
local M = {}

local function sayMyName()
  print('이소룡')
end

function M.sayHello()
  print('안녕하세요')
  sayMyName()
end

return M
