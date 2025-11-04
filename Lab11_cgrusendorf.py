def main():
    degree = input("Please input the degrees of rotation:")
    degree = int(degree)
    final = reduce(degree)
    if final == None:
        print("Error Invalid Input")
    else:
        print(f'Final angel is {final} degrees.')

def reduce(rotation):
    try:
        if isinstance(rotation, int) == False:
            raise TypeError("Numeric input only")
    except TypeError as e:
        return None
    else:
        return rotation % 360