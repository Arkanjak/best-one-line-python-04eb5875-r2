python_line = "from collections import Counter;s={(1,0),(2,1),(0,2),(1,2),(2,2)};[(s:={c for c,n in Counter((x+i,y+j)for x,y in s for i in(-1,0,1)for j in(-1,0,1)if i or j).items()if n==3 or n==2 and c in s})for _ in range(4)];print('\\n'.join(''.join('#'if(x,y)in s else'.'for x in range(6))for y in range(6)))"
print(python_line)
