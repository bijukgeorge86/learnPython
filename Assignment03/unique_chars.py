#Unique Characters

print(" <--- Unique Characters ---> ")

def has_unique_chars(s):

    if len(s) > 128:
        return False

    seen = [False] * 128

    for char in s:
        ascii_val = ord(char)
        if seen[ascii_val]:
            return False
        seen[ascii_val] = True

    return True

user_input = input("Enter a String: ")
print(has_unique_chars(user_input))