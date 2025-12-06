import random as rand
n=rand.randint(0,101)
print("i have thought of a number from 0 to 100 and you have to geuss it and write it in the input below and do it in 6 attmpnts")
inu=int(input("enter your geuss:"))
v=0
while v<=5:
    if inu<n:
        print("the number is more you have ",5-v," tries left")
        v=v+1
        inu=int(input("enter your geuss:"))
    elif inu>n :
        print("the number is less you have ",5-v," tries left")
        v=v+1
        inu=int(input("enter your geuss:"))
    else:
        print("you won the number is ",n,"you got it in ",v," attmpnts")
        break    