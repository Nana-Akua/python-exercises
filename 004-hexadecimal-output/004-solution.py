



def hex_output():
    user_val = input("Enter a hex value: ")
    decnum = 0
    for index, hex_num in enumerate(reversed(user_val)):
        decnum += int(hex_num)*(16**index)
    return decnum

def another_conversion():
    again = input("Do you want another conversion? (y/n)")
    if again == "n":
        print("Thank you. See you later !!!")
        return False
    return True

another = True

while another:

    hex_conversion = hex_output()

    print(f'The decimal equivalent to is: {hex_conversion}')

    another = another_conversion()
