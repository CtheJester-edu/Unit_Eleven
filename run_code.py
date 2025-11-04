from Lab11_cgrusendorf import reduce

# Code by Caleb Grusendorf
#11/4/2025
#This code is the user interface for a function meant to reduce a degree input by removing all multipuls of 360. The function can also resolve negative degrees.

def main():
    degree = input("Please input the degrees of rotation:")
    degree = int(degree)
    final = reduce(degree)
    if final == None:
        print("Error Invalid Input")
    else:
        print(f'Final angel is {final} degrees.')
