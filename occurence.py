#take input of a word
string = input("Please enter your word: ")
#take input of character
char = input("Please enter your character: ")
i = 0
count = 0
#loop will find occurence of character
while(i < len(string)):

    if(string[i] == char):
        count = count + 1
    i = i + 1

#display the result
print("The total number of times ", char, " has occured = ", count)