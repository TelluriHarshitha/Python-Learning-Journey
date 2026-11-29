def find_max(n):
  if len(n)>=1:
    max=n[0]
    for i in n:
      if i>max:
        max=i
    return max
x=[12, 45, 7, 89, 23, 56]
print(find_max(x))
