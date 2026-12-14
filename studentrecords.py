file=open('student.txt','w')
file.write("nobita, class 5, 0 marks\n")
file.write("shizuka, class 5, 80 marks")

file.close()

file1=open('student.txt','r')
print(file1.read())

file1.close()