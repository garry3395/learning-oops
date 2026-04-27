num =int(input("Enter a number: "))
digit=int(input("Enter a digit"))
f=0
while num>0:
  r=num%10
  if(r==digit):
    f=f+1
  num=num/10





print(f)