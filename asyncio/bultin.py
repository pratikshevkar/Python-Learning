# import math

# print(math.ceil(1.2))
# print(math.floor(1.2))
# print(math.sqrt(81))
# print(math.factorial(3))

# import datetime

# print(datetime.datetime.now())
# print(datetime.date.today())
# print(datetime.timedelta(hours = 2))

# print(datetime.datetime.now() + datetime.timedelta(hours=1))

nums = [2,4,3]
r1 = list(map(lambda x:x*2,nums))
print(r1)
r2 = list( filter(lambda x:x%2,nums) )
print(r2)

from functools import reduce

r3 = reduce(lambda x,y:x+y,nums)
print(r3)