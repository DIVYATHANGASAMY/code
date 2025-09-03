print("FILES-READING AND WRITING")
def write_student_data(filename):
    with open (filename,'w') as file:
        num_student=int(input("\nEnter the number of student:"))
        for i in range(num_student):
            print(f"\nEnter the details for student {i+1}:")
            name=input("name:")
            roll_no=input("roll no:")
            marks=input("marks:")
            file.write(f"{name},{roll_no},{marks}\n")
        print("Student data written file successfully.")

def read_student_data(filename):
    try:
        with open(filename,'r')as file:
            print("\n Reading student data from file:")
            print(f"{'name':<15}{'roll no':<15}{'mark':<15}")
            print("~"*35)
            for line in file:
                name,roll_no,marks = line.strip().split(',')
                print(f"{name:<15}{roll_no:<15}{marks:<15}")
    except FileNotFoundError:
          print("ERROR : File not found error")

def main():
    filename="Student.txt"
    write_student_data(filename)
    read_student_data(filename)

if __name__ =="__main__":
    main()



