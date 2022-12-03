import random

def randomCombination(pA, k):
	A = pA.copy()
	chooses = []
	for _ in range(k):
		i = random.randrange(0, len(A))
		chooses.append(A[i])
		del A[i]
	chooses.sort()
	return chooses

def combination(A, m): 
	chooses1 = []
	c(A, len(A), m, chooses1, m)

def c(A, n, k, chooses1, m): 
	if len(chooses1)==m:
		print(chooses1)
		return
	if n <= 0: return
	c(A,n-1,k,chooses1,m) 

	chooses1.append(A[n-1])
	c(A,n-1,k-1,chooses1,m) 
	del chooses1[-1]

combination([1,2,3,4,5,6], 2)



