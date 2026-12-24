# write a program which accepts one character and checks whether it is vowel or consonent 
# Input : a
# Output : Vowel 



def CheckVowel(Char):
    if Char in "aeiouAEIOU":
        return "Vowel"
    else:
        return "Consonant"

def main():
    value = input("Enter Character: ")

    Result = CheckVowel(value)

    print("Result is:", Result)

if __name__ == "__main__":
    main()
