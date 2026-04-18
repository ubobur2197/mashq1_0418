# 1
nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: x**2 if x % 2 == 0 else x**3, nums))
print(result)


# 2
from functools import reduce
nums = [1, 2, 3, 4]
fact = reduce(lambda x, y: x * y, nums)
print(fact)


# 3
def gen():
    for i in range(1, 6):
        yield i**2

print(list(gen()))


# 4
class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1

a = Counter()
b = Counter()
c = Counter()
print(Counter.count)


# 5
try:
    x = int("abc")
except ValueError:
    print("Xatolik")
