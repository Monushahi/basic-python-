name = input("Enter the name of student: ")
print("Enter the subject marks:")

hindi = int(input("Enter the marks of Hindi: "))
math = int(input("Enter the marks of Math: "))
english = int(input("Enter the marks of English: "))
sst = int(input("Enter the marks of SST: "))
science = int(input("Enter the marks of Science: "))

total = hindi + math + english + sst + science

print("Total marks of", name, "is:", total)
average = total/5
print("average of mark", average )

