#1

people = [
    {"name": "John", "age": 20},
    {"name": "Sam", "age": 15},
    {"name": "Alex", "age": 25}
]

result = list(
    map(lambda x: x["name"],
        filter(lambda x: x["age"] >= 18, people))
)

print(result)

#2

from functools import reduce

numbers = [2, 3, 4]

result = reduce(lambda x, y: x * y, numbers)

print(result)

#3

numbers = [1, 2, 3, 4, 5, 6]

result = [x**2 for x in numbers if (lambda n: n % 2 == 0)(x)]

print(result)

#4

check = lambda x: x.isdigit()

print(check("123"))
print(check("abc"))

#5

from datetime import datetime

date = datetime.now()

extract = lambda d: (d.year, d.month, d.day)

print(extract(date))

#6

from functools import reduce

fibonacci = lambda n: reduce(
    lambda seq, _: seq + [seq[-1] + seq[-2]],
    range(n - 2),
    [0, 1]
)

print(fibonacci(7))