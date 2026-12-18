# import asyncio

# async def greet():
#     print("welcome")
#     await asyncio.sleep(2)
#     print("hello")

# asyncio.run(greet())

# import asyncio

# async def new():
#     print("this")
#     await asyncio.sleep(1)
#     print("is not")
#     await asyncio.sleep(2)
#     print("multithreading")

# asyncio.run(new())

import asyncio

async def tas(t1):
    print(t1)
    await asyncio.sleep(2)
    print(t1)

async def main():
    await asyncio.gather(
        tas("t1"),
        tas("t2")
    )

asyncio.run(main())