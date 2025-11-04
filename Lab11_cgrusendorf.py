# Code by Caleb Grusendorf
#11/4/2025
#This code is a function meant to reduce a degree input by removing all multipuls of 360. Can also resolve negative degrees.

def reduce(rotation):
    try:
        if isinstance(rotation, int) == False:
            raise TypeError("Numeric input only")
    except TypeError as e:
        return None
    else:
        return rotation % 360