n=int(input("enter the value of terms"))
sum=0
i=1
while i<=n:
    sum=sum+i
    i= i+1

print("\nsum=",sum)















numb=int(input("enter a number "))
sum=0
temp=numb 
while temp>0:
   digit=temp%10
   sum+=digit ** 3 
   temp //=10
if numb==sum:
      print(numb,"it is an armstrong number")
else:
       print(numb,"is not an armstrong number")