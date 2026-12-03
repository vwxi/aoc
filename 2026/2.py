p=open(__import__("sys").argv[1]).read().strip()
c=0
for i in p:
  d="roygbv".index(i)-(c%6)
  c+=d if d > 0 else 6+d
print(c)
