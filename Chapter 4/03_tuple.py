a=(1, 2, 3, 45, 67, False, "hello")

print(a)

n=a.count(3)
print("Count of 3:", n)

index_of_45=a.index(45)
print("Index of 45:", index_of_45)

# Tuples are immutable, so the following operations would raise errors
#a[0] = 100
#del a[1]
#a.append(200)

# However, we can create a new tuple by concatenation
b = a + (200,)
print(b)

