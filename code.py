

#rock,paper,sisccor
def fun(user,computer):

    print("computer : ",computer)

    if(user=='r' and computer=='s') or (user=='p' and computer=='r') or (user=='s' and computer =='p'):
        return 1,0

    elif user==computer:
        return 0,0
    else :
        return 0,1

import random

print("use 'r' for rock,'s' for siccors and 'p' for paper\n")


user_points=0
computer_points=0

rounds=3
plays=1

while(rounds):
    print(f"\nRound : {plays}")
    user=input("\nuser : ")

    if user not in ['r','p','s']:
        print("\ninvalide letter!! Please use 'r','s','p' only.")
        print("\nuser points : ",user_points)
        print("computer points : ",computer_points)        
        plays=plays+1
        continue

    computer=random.choice(['r','p','s'])

    u,c=fun(user,computer)
    
    if(u==c):
        print("\nuser points : ",user_points)
        print("computer points : ",computer_points)        
        plays=plays+1
        continue

    user_points=user_points+u
    computer_points=computer_points+c

    
    print("\nuser points : ",user_points)
    print("computer points : ",computer_points)
    
    rounds=rounds-1
    plays=plays+1


if(user_points>computer_points):
    print("You won")
elif(user_points<computer_points):
    print("computer won")
else:
    print("tie")
