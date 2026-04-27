#making square by using recursion
def square(n):
  if( n == 0):
    return 0
  else:
    return (n + square(n-1) + square(n-1))

print(square(5))