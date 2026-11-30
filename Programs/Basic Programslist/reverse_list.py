#using two pointer approach
def reverselist(n):
  s=0
  e=len(n)-1
  while s<e:
    n[s],n[e]=n[e],n[s]
    s=s+1
    e=e-1
  return n
num=[5,6,19,23,44,53,56]
res=reverselist(num)
print(res)
