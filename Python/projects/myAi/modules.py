def search(map):
  for my in range(len(map)):
    for mx in range(len(map[my])):
      if map[my][mx] == 2:
        return mx, my

class bot:
  def __init__(self, map):
    self.x, self.y = search(map)  
    self.map = map

  def u(self):
    res = 0
    while self.map[self.y - res - 1][self.x] == 0:
      res += 1
      if self.y - res <= 0:
        break
    return res 
  
  def d(self):
    res = 0
    while self.map[self.y + res + 1][self.x] == 0:
      res += 1
      if self.y + res + 1 == len(self.map):
        break
    return res

  def l(self):
    res = 0
    while self.map[self.y][self.x - res - 1] == 0:
      res += 1
      if self.x - res - 1 < 0:
        break
    return res
  
  def r(self):
    res = 0
    while self.map[self.y][self.x + res + 1] == 0:
      res += 1
      if self.x + res + 1 >= len(self.map[self.y]):
        break
    return res 