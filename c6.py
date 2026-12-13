s = "JAMES"
sum = 0
for i in range(len(s)):
    k=i+1
    j=ord(s[i])
    
    if k%2==1 or j%2==1:
        result = k*j
        sum +=result
print(sum)