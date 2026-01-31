#write a python program to check an alphabet is vawel or consonant using if else statement.
#alphabet can be both upper case and lower case.
alphabet = input("Enter an alphabet: ").lower()
if alphabet in ['a', 'e', 'i', 'o', 'u']:
    print(f"{alphabet} is a vowel.")
else:
    print(f"{alphabet} is a consonant.")