import sys

def search(map: list[int], sn: int) -> tuple[int, int]:
  for my in range(len(map)):
    for mx in range(len(map[my])):
      if map[my][mx] == sn:
        return mx, my

class bot:
  def __init__(self, map):
    self.x, self.y = search(map, 2)  
    self.map = map

  def u(self):
    res = 0
    while self.y - res <= 0 and self.map[self.y - res - 1][self.x] == 0:
      res += 1
    return res 
  
  def d(self):
    res = 0
    while self.y + res + 1 != len(self.map) and self.map[self.y + res + 1][self.x] == 0:
      res += 1
    return res

  def l(self):
    res = 0
    while self.x - res - 1 >= 0 and self.map[self.y][self.x - res - 1] == 0:
      res += 1
    return res
  
  def r(self):
    res = 0
    while self.x + res + 1 != len(self.map[self.y]) and self.map[self.y][self.x + res + 1] == 0:
      res += 1
    return res 

def view(matrix: list[list[int]], flag: bool) -> None:
  if flag:
    frame = "\n".join("".join(map(str, row)) for row in matrix)
  else:
    frame = "\n".join(" ".join(map(str, row)) for row in matrix)
  
  sys.stdout.write("\033[H" + frame + "\n")
  sys.stdout.flush()