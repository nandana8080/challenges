
sub1=78
sub2=85
sub3=92
sub4=74
sub5=88
total_marks  =sub1+ sub2 + sub3 + sub4 + sub5
print("Total marks =",total_marks)
percentage= (total_marks/500)*100
print("PERCENTAGE=",percentage)
if percentage>=90:
  print("grade = A+")
elif percentage>=80:
  print("grade = A")
elif percentage>=70:
    print("grade = B+")
elif percentage>=60:
    print("grade = B")
elif percentage>=50:
    print("grade = C")
elif percentage>=40:
    print("grade = D")
else:
   print("FAILED")
   