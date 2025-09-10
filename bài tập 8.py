# 1.Write a Python function to find the maximum of three numbers.
def max_of_two(x,y):
    if x > y:
        return x
    else:
        return y
def max_of_three(x, y, z):
    return max_of_two(x, max_of_two(y, z))
print("C1. max of three: ",max_of_three(16, 33, 55))

# 2.Write a Python function to sum all the numbers in a list.
def sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
print("C2. Sum of '12,55,25,85,34,68': ",sum((12,55,25,85,34,68)))

# 3.Write a Python program to reverse a string.
def str_reverse(string):
    r_string = ''
    i = len(string)
    while i > 0:
        r_string += string[i-1]
        i -= 1
    return r_string
print("C3. Reverse of 'Tu tu tu tu Max Verstappen': ",str_reverse('Tu tu tu tu Max Verstappen'))

# 4.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(a):
    if a == 0:
        return 1
    return a * factorial(a-1)
a = int(input('Enter a number to calculate the factorial: '))
print("C4. Factorial: ",factorial(a))

# 5.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
def check_prime(a):
    if a < 2:
        return False
    i = 2
    while i * i <= a:
        if a % i == 0:
            return False
        i += 1
    return True
test_prime = [44,63,22,45,7,91]
print("C5. 44,63,22,45,7,91")
for num in test_prime:
    print(f'Is {num} prime? : {check_prime(num)}')


# 6.Write a Python function to print
# 1.all prime numbers that less than a number (enter prompt keyboard).
# 2.the first N prime numbers
def check_prime(a):
    if a < 2:
        return False
    i = 2
    while i * i <= a:
        if a % i == 0:
            return False
        i += 1
    return True
print("C6.")
def c6(a,n):
  print(f'C6.1 all prime numbers less than {a} is: ',end = '')
  for i in range(2,a):
    if check_prime(i):
      print(i,end = ",")
  print()
  print(f'C6.2 the first {n} prime numbers is: ',end = '')
  dem = 1
  gt = 2
  print(gt,end =',')
  odd = gt +1
  while dem < n:
    if check_prime(odd):
      print(odd,end = ',')
      dem += 1
    odd += 2
  print()
c6(10,15)

# 7.Write a Python function to check whether a number is "Perfect" or not. Then print all perfect number that less than 1000.
def check_perfect(a):
  for p in range(1, 34):
    if check_prime(p):
        tmp1 = 2**p - 1
        if check_prime(tmp1):
            tmp2 = 2**(p - 1)
            if tmp1 * tmp2 == a:
                return True
  return False
def c7():
    n = 1000
    for i in range(1, n + 1):
        if check_perfect(i):
            print(i, end=" ")
print('C7. Perfect numbers less than 1000 is:')
c7()


# 8.Write a Python function to check whether a string is a pangram or not.
# (Note : Pangrams are words or sentences containing every letter of the alphabet at least once. For example : "The quick brown fox jumps over the lazy dog"
def check_pangram(sentence):
    sentence = sentence.lower()
    letters = set()
    for ch in sentence:
        if 'a' <= ch <= 'z':
            letters.add(ch)
    return len(letters) == 26
def c8():
    sentence = input('\nC8. Enter a string to check the pangram: ')
    if check_pangram(sentence):
        print('->This string is a pangram')
    else:
        print('->This string is not a pangram')
c8()
