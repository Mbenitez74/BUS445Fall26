# Homework 3 - Development Environment Readiness Check
# Marcos Benitez

print("Hello, I am Marcos Benitez, and my student ID is R02262167.")

def mean_and_max(numbers):
    mean = sum(numbers) / len(numbers)
    maximum = max(numbers)
    return mean, maximum

numbers = [10, 20, 30, 40, 50]

mean, maximum = mean_and_max(numbers)

print("Numbers:", numbers)
print("Mean:", mean)
print("Maximum:", maximum)