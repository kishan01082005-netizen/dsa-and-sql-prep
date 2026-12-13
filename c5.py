input=[1,1,3,3,4]
count=0
d={}
for i in range(len(input)):
    if input[i] not in d:
        d[input[i]]=1
    else:
        input[i]+=1
        d[input[i]]=1
        count+=1
print(count)