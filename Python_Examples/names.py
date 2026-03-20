# Justin Ford
# Airport Names
# BR04
# July 16, 2025

def airport_name_finder(airport, city, method):
    # Discerns if method is name
    if (method.lower() == "name"):
        # Creates split and empty string
        air_name = airport.split()
        code = ""
        # Adds uppercase letters to string based on length of airport argument
        # Then returns the final code in uppercase letters
        if (len(air_name) > 3):
            print("True")
            for letter in air_name[0]:
                if (letter.isupper() == True):
                    code += letter
                elif (len(code) == 2):
                    code += letter
            for letter in air_name[1]:
                if (letter.isupper() == True):
                    code += letter
                elif (len(code) == 2):
                    code += letter
            for letter in air_name[2]:
                if (letter.isupper() == True):
                    code += letter
                elif (len(code) == 2):
                    code += letter
            if (len(code) == 3):
                code.upper()
                return code.upper()
                    
        elif (len(air_name) == 3):
            for letter in air_name:
                if (letter.isupper() == True):
                    code += letter
            if (len(code) == 3):
                code.upper
                return code.upper()
        else:
            for letter in air_name[0]:
                if (letter.isupper() == True):
                    code += letter
                elif (len(code) == 2):
                    code += letter
            if (len(code) == 3):
                code.upper()
                return code.upper()
    #Discerns if method is city                
    elif (method == "city"):
        # Takes the first three letters, uppercases them and adds them to code
        city_code = city
        code = city_code[0:3]
        code.upper()
        return code.upper()
# Main Function to activate finder function
def main():
    # Collects parameters and sends them to the above function
    airport = input("What is the name of the airport?\n")
    city = input("What city is it located in?\n")
    method = input("Does the airport code come from the name or the city?\n")
    code = airport_name_finder(airport, city, method)
    # prints out result of above function and inputs
    print("Name of airport:\n%s\nName of city:\n%s\nCoding Method:\n%s\n%s - %s - %s" % (airport, city, method, airport, city, code))



# calls main function
main()
