print("contact book")
dict=[]
while True:
 print("what do you wanna do?\n1.view the saved contacts\n2.add new contact\n3.delete a contact\n4.exit")
 a=int(input("enter your choice(1,2,3,4)"))
 if a<1 or a>4:
    print("invalid input")
 if a==1:
     print(dict)
 if a==2:
     b=input("enter the name of the contact you wanna add: ")
     c=input(f"enter the number of {b}:")
     if c.isdigit():
      p=len(c)
      if p!=10:
         print("the number should be 10 digits")
      else:
       dict.append((b,c))
       print("contact added")
     if c.isalpha():
      print("only number is allowed no letters")
     
 if a==3:
     n=input("enter the name of the contact you wanna delete")
     found=False
     for i in dict:
      if i[0]==n:
       dict.remove(i)
       print("contact removed")
       found=True
     if not found:
        print("no such name found in your contats")
 if a==4:
     break

    
