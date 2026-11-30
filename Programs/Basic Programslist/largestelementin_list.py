def largestnumber(n):
  max=n[0]
  for i in n:
    if i>max:
      max=i
  return max
num=[23,5,6,56,19,53,44]
res=largestnumber(nums)
