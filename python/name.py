class student:
    
    rollno=42
    name='Tarun'
    def display(self):
        print("Roll no is:",self.rollno)
        print("Name:",self.name)
s1=student()
s1.display()
s2=student()
s2.rollno=41
s2.name='Raju'
s2.display()
        
