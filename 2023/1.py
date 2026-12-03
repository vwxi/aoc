from sys import argv
import re
f=open(argv[1],"r")
b=f.read()
b=b.split("\n")[:-1]
s1=0
s2=0
r=re.compile(r"(?=(one|two|three|four|five|six|seven|eight|nine|ten|[0-9]))")
n=['zero','one','two','three','four','five','six','seven','eight','nine']
for i in b:
	a=list(re.sub("\D", '', i))
	b=[n.index(y) if y.isalpha() else int(y) for y in r.findall(i)]
	print(i,b)
	s1+=int(a[0])*10+int(a[-1])
	s2+=int(b[0])*10+int(b[-1])

print(s1)
print(s2)
