import random
list(range(1,5))
def randomBinaryString(n):
    r = []
    for i in range(n):
        r.append(random.choice([1,2,3,4,5]))
        if(r == i):
            r[i]-r
    return r

for i in range(5):
    print(randomBinaryString(5))



