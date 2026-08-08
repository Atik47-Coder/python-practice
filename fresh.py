n=int(input())
count=0
while True : 
    if(n%2==1):
        print(n)
        n+=1
        count+=1
    else :
        n+=1
    if(count==6):
        break

