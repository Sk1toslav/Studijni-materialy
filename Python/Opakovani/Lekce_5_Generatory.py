def odpocet(start: int):
    while start > 0:
        yield start            
        start -= 1
    yield("Start!")

for i in odpocet(3):
    print(i)

