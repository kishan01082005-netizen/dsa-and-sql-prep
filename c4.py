S = "1a2b3c4d5"
counter=0
for i in range(len(S)):
    if S[i].isalpha():
        if S[i-1].isdigit() and S[i+1].isdigit():
            counter+=1
print(counter)