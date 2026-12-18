import random
sic_num=random.randint(1,21)
print("Gess the number between 1 and 20 ")
for gess in range(1,8):
    print("Gess a number ")
    num=int(input(""))
    if num < sic_num:
        print("Number is Low try High ")
    elif num > sic_num:
        print("Numer is High try low ")
    else:
        break
if num==sic_num:
    print("YOU GESS RIGHT !! "+" at "+str(gess))
else:
    print("YOU ARE OUT !!! " +" THE NUMBER IS "+str(sic_num))


