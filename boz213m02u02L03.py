
text = input("Metin girin: ")

# Bosluklari kaldir
text = text.replace(" ", "")

# Tum harfleri kucuk harfe donustur
text = text.lower()

# Palindrom kontrolu
if text != "" and text == text[::-1]:
    print("It's a palindrome")
else:
    print("It's not a palindrome")
