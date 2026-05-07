import math
# Function to check if a number is prime
def is_prime(n):
   if n <= 1:
       return False # Numbers <= 1 are not prime
   if n == 2:
       return True # 2 is the only even prime number
   if n % 2 == 0:
       return False # Eliminate even numbers > 2
   # Check divisors from 3 to sqrt(n), skipping even numbers
   for i in range(3, int(math.sqrt(n)) + 1, 2):
       if n % i == 0:
           return False
   return True
# Example usage
num = int(input("Enter a number: "))
if is_prime(num):
   print(f"{num} is a prime number")
else:
   print(f"{num} is not a prime number")
