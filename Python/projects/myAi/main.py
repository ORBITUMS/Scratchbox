map = [
  [0,2,0,0,0,0,0,0,0,0], # 0
  [1,1,1,1,1,1,1,1,1,0], # 1
  [0,0,0,0,0,0,0,0,0,0], # 2 
  [1,1,0,1,1,0,1,0,1,1], # 3 
  [0,0,0,1,0,0,1,0,0,0], # 4
  [1,1,1,1,1,0,1,1,1,0], # 5 
  [3,0,1,0,0,0,1,0,1,0], # 6
  [0,0,0,0,1,0,1,0,0,0]  # 7
]

import sys

sys.stdout.write("\033[2J\033[H")
sys.stdout.flush()

import modules as m

if __name__ == "__main__":
  bot1 = m.bot(map)
  m.view(map,1)
  print(f"{bot1.x} {bot1.y}")
  print(f" {bot1.u()}")
  print(f"{bot1.l()} {bot1.r()}")
  print(f" {bot1.d()}")

