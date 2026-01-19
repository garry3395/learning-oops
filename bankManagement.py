from pathlib import Path
import json
import string 
import random


class Bank:
  database='data.json'
  data=[]
  try:
    if Path(database).exists():
     with open(database,'r') as fs:
      data=json.loads(fs.read())
    else:
      print("file not found")
  except Exception as e:
    print(f"error is {e}")
  @staticmethod
  def update():
    with open(Bank.database,'w') as fs:
      fs.write(json.dumps(Bank.data))
  @classmethod
  def __accountGenerate(cls):
    alpha=random.choices(string.ascii_letters,k=3)
    num= random.choices(string.digits,k=3)
    spchar=random.choices("!@#$*&",k=1)
    id= alpha+num+spchar
    random.shuffle(id)
    return "".join(id)
  

  def createAccount(self):
   info={
     "name":input("enter your name :"),
     "age":int(input("enter your age :")),
     "pin":int(input("enter your 4 number pin :")) ,
     "accountNumber":Bank.__accountGenerate(),
     "balance":0
   }
   if(info['age']<18 or  len(str(info['pin']))!=4):
     print("you are not eligible to create account")
   else:
     print("account has been created successfully")
     for i in info:
       print(f"{i}:{info[i]}")
     print("please keep your account number safe")
     Bank.data.append(info)
     Bank.update()
  def depositMoney(self):
   accNumber=input("enter your account number:\t")
   pin= int(input("enter your 4 digits pin"))
   userData=[i for i in Bank.data if i['accountNumber']== accNumber and i['pin']==pin]
   if userData==False:
    print('sorry no data here')
   else:
    amount= int(input("how much you want to deposit :"))
    if(amount>10000 and amount<0):
      print("sorry you can't deposit amount more than 10,000")
    else:
      userData[0]['balance']+=amount
      Bank.update()
      print("amount enter succesfully")


  def withdrawMoney(self):
   accNumber=input("enter your account number:\t")
   pin= int(input("enter your 4 digits pin"))
   userData=[i for i in Bank.data if i['accountNumber']== accNumber and i['pin']==pin]
   if userData==False:
    print('sorry no data here')
   else:
    amount= int(input("how much you want to withdraw :"))
    if(userData[0]['balance']<amount):
      print("sorry ,invalid balance")
    else:
      userData[0]['balance']-=amount
      Bank.update()
      print("amount withdraw succesfully")
  def showDetails(self):
     accNumber=input("enter your account number:\t")
     pin= int(input("enter your 4 digits pin"))
     userData=[i for i in Bank.data if i['accountNumber']== accNumber and i['pin']==pin]
     print('your information are :')
     for i in userData[0]:
       print(f'{i} :{userData[0][i]}')
  def  updateDetails(self):
     accNumber=input("enter your account number:\t")
     pin= int(input("enter your 4 digits pin"))
     userData=[i for i in Bank.data if i['accountNumber']== accNumber and i['pin']==pin]
     if userData==False:
      print('sorry no data here')
     else:
      print("what do you want to update ?")
      print("1 → Name")
      print("2 → Age")
      print("3 → Pin")
      choice=int(input("enter your choice :"))
      if choice==1:
        newName=input("enter your new name :")
        userData[0]['name']=newName
        Bank.update()
        print("name updated successfully")
      elif choice==2:
        newAge=int(input("enter your new age :"))
        userData[0]['age']=newAge
        Bank.update()
        print("age updated successfully")
      elif choice==3:
        newPin=int(input("enter your new pin :"))
        userData[0]['pin']=newPin
        Bank.update()
        print("pin updated successfully")
      else:
        print("invalid choice")
  def closeAccount(self):
     accNumber=input("enter your account number:\t")
     pin= int(input("enter your 4 digits pin"))
     userData=[i for i in Bank.data if i['accountNumber']== accNumber and i['pin']==pin]
     if userData==False:
      print('sorry no data here')
     else:
      Bank.data.remove(userData[0])
      Bank.update()
      print("your account has been closed successfully")
 


user=Bank()


print("""press 1 for creating account
          press 2 for depositing money in  the bank 
          press 3 for withdrawing the money from the bank 
          press 4 for checking the balance 
          press 5 for updating the acoount details 
          press 6 for closing the account
 """)

check = int(input('enter the operation you want to perform :'))
if check==1:
  user.createAccount()
if check==2:
  user.depositMoney()
if check==3:
  user.withdrawMoney()
if check==4:
  user.showDetails()
if check==5:
  user.updateDetails()
if check==6:
  user.closeAccount()