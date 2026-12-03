p=[*open(__import__("sys").argv[1]).read().strip()]
#1
c=0
def d(g):
	global c
	x="roygbv".index(g)-(c%6)
	return x if x>0 else 6+x
for i in p: c+=d(i)
print(c)
#2
c=0
for i in range(len(p)): 
	q=max(range(len(p)),key=lambda x: d(p.__getitem__(x)))
	c+=d(p[q])
	del p[q]
print(c)
