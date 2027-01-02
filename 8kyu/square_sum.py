# Complete the square sum function so that it squares each number passed into it and then sums the results together
# Link: https://www.codewars.com/kata/515e271a311df0350d00000f


# Solution

def square_sum(numbers):
    result = 0

    for number in numbers:
        result += number ** 2

    return result
