N = 5
counter= 0
A = [5, 3, 2, 4, 1]
stack = []
for i in range(len(A)):
    if len(stack) == 0:
        stack.append(A[i])
    elif A[i] <= stack[-1]:
        stack.append(A[i])
    else:
        while len(stack) > 0 and A[i] > stack[-1]:
            stack.pop()
            counter+=1
        stack.append(A[i])
print(counter)