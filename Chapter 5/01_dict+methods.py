marks={
    "Khushi": 100,
    "Sanjana": 90,
    "Emma": 45
}
print(marks)
print(marks["Khushi"])
marks["Emma"]=55
print(marks)

print(marks.get("Sanjana"))
print(marks.items())
print(marks.keys())
print(marks.values())

marks.update({"Khushi": 95})
print(marks)
