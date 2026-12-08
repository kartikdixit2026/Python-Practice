class student:
    def __init__(self,name,roll_no,age,marks):
        self.name=name
        self.age=age 
        self.marks=marks
        self.roll_no=roll_no

    def display(self):
        print(f"name: {self.name}, roll number: {self.roll_no}, age: {self.age}, marks: {self.marks} ")

    def qualifyforscholarship(self):
        if self.age>=21 and self.marks>=180:
            print(f"The candidate {self.name}, {self.roll_no} is qualified for the Educational Scholarship")
        else:
            print(f"scholarship not available for {self.name}, {self.roll_no}")

student1=student("Tony","ironman123",42,196)
student2=student("Thor","loveandthunder1",1500,178)
student3=student("Steve","civilwar1",45,200)
student4=student("Peter","spiderman123",15,182)

student1.display()
student2.display()
student3.display()
student4.display()
student1.qualifyforscholarship()
student2.qualifyforscholarship()
student3.qualifyforscholarship()
student4.qualifyforscholarship()

    
