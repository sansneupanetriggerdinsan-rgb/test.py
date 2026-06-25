#1 set secret number
secret= 27
attempts= 5
print("guess the secret number between 1 to 50!")

#2 loop until attempts are over
while attempts >0:

    #4 show remaining hearts
    hearts=""
    for i in range(attempts):
        hearts= "❤️"
    print ("remaining"❤️)

#1 read playera guess
guess= int(input("enter your guess:"))

#3 hint
if guess== secret:
    print("YOU WON WOHOO!")

elif abs(secret - guess)<= 5:
    print ("🔥 hot")
elif abs(secret - guess)<= 10:
    print ("🌡️ warm")
elif abs(secret - guess)<= 10:
    print ("🥶 cold")
elif abs(secret - guess)<= 10:
    print ("ice cold")

    attempts= attempts -1 

# 5 reveal number if lost
if attempts == 0:
    print("GAME OVER! The number was {secret}")