Math=int(input("Enter your marks for math: "))
English=int(input("Enter your marks for english: "))
Science=int(input("Enter your marks for science: "))
Hindi=int(input("Enter your marks for hindhi: "))
sum=Math+English+Science+Hindi
print("The sum of all your grades together is",sum)
perc=(sum/400)*100
print("The percent of all your grades are",perc,"%")