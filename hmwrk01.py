def hmwrk01_temp_cnvrt():

# input
C_temp = input("enter temperature in celsius: ")

# Conversion
celsius = float(C_temp)

# Formula
fahrenheit = (celsius * 9/5) + 32

# output
print(f"The temperature in Fahrenheit is: {fahrenheit:.2f}°F")

# call function
if __name__ == "__main__":
    hmwrk01_temp_cnvrt()

