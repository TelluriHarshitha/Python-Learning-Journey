Tuple ---->is also one of the built-in datacollection in Python.
tuple follows order,allows duplicates,hetergenous values,and immutable.
tuple has only 2 built in functions

1.count() --->it counts that the element how many times is being repeated.
2.index()--->return the index of the element

why tuple has only 2 built in functions?
because of tuple is immutable means once we create the tuple we cannot able to do mkodifications in tuple.
so the count(),index() does not do any modifications Hence,it was allowed.


Does the tuple allows tuple comphrension?
No,tuple does not allows a dedicated  tuple comphrension because python treates the syntax differently.
Ex:  x=(10)
print(type(x)) ---><class 'int'>
y=(10,)
print(type(y)) ---><class 'tuple'>

z=(i for i in range(1,11))
print(z)  --><generator object address>
