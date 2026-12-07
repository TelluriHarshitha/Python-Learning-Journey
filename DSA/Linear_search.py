'''Linear search --- It is one of the searching technique is used to find that the  element is present in a list or not.
it is useful on sorted and unsorted  and best for the smallest set of list --but the time complexity is large O(n)'''

def find_element(arr,target): 
  for i in range(0,len(arr)): 
    if arr[i]==target:
      return 'Found'
  return 'Not Found'
arr=[12,43,6,2,16,8,46]
target=56
res=find_element(arr,target)
print(res)
