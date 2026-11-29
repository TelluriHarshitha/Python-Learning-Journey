def secondmax(n):
  max=smax=n[0]
  for i in range(n[1:]):#4
    if i>max:# 4>10 and 10>10,25>10 and 10
      smax=max
      max=i
    if i>smax and i<max:
      smax=i
  return smax
x=[10,4,25,25,55,16,8]
res=secondmax(x)
print(res)
