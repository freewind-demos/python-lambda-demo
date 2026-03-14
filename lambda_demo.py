# Python Lambda

# Lambda 函数
add = lambda x, y: x + y
print(add(1, 2))

# sorted with lambda
students = [("张三", 85), ("李四", 92), ("王五", 78)]
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
print(sorted_students)

# map with lambda
nums = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, nums))
print(doubled)

# filter with lambda
evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)
