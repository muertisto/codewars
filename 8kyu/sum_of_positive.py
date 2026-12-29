# You get an array of numbers, return the sum of all of the positives ones.
# Link: https://www.codewars.com/kata/5715eaedb436cf5606000381


# Solution

def positive_sum(arr):
    return sum(x for x in arr if x > 0)

