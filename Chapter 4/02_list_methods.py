fruits=["apple", "banana", "cherry", "date", "elderberry"]
print(fruits)

fruits.append("fig")
print(fruits)

fruits.insert(2, "blueberry")
print(fruits)

fruits.remove("date")
print(fruits)

popped_fruit = fruits.pop()
print(fruits)

print("Popped fruit:", popped_fruit)

fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)