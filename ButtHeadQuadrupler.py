#Butthead Quadrupler Finder by Jake Watt 12/09/26
#Inspired by Vsauce https://www.youtube.com/shorts/y-TQq6sQ4Z0
#A ButtHead Quadrupler is a number where moving the last digit to the front multiplies the original number by 4. 

def rearrange(x):
    stringy=list(str(x)) #Converts integer x into a string, then converts the string to a list of characters.
    butthead=stringy[-1] #Stores the last character in a string.
    strlen=len(stringy)
    for i in range (0,strlen-1):
        butthead=str(butthead)+str(stringy[i]) #Each character except the last one is then concatenated to the string.
    return int(butthead)

x=1
max = 1000000
while x>0 and x<max:
    if rearrange(x) == 4*x: #Checks that the rearranged number is equal to 4x the starting number.
        print("Butthead Quadrupler found! "+str(x))
        x=x+1
    else:
        x=x+1 #No output for failed x, moves on to the next x.

print("Max reached")
