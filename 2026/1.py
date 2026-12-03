b=list(filter(lambda z: z != "", open(__import__("sys").argv[1], "r").read().split("\n")))
# for part 2 sub -3: with :3
print(__import__("functools").reduce(int.__mul__, map(int, sorted({i: b.count(i) for i in b}, key=lambda x: b.count(x))[:3])))
