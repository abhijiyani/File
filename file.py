# Take a File Name From User and Add Content into File.

# myfilename = input("Enter File Name :")
# myfilecontent = input("Enter File Content :")

# myfile = open(myfilename,'a')
# myfile.write(myfilecontent)
# myfile.close()
# print("File is Create")

# Take a File Name from User check if file is present then append the content.

# myfilename = input("Enter File Name :")
# myfilecontent = input("Enter File Content :")

# with open(myfilename, 'a') as myfile:
#         myfile.write(myfilecontent + '\n')
# print("Content appended to file.")

# Take a File Name from User and Ask Question W,R,A based on Selection if W A then Take Content and Add into file R Print the Data

myfilename = input("Enter the file name: ")
operation = input("Choose operation - W (write), R (read), A (append): ").upper()
myfilecontent = input("Enter File Content :")


myfile = open(myfilename,'a')
myfile.write(myfilecontent)
myfile.close()
print("File is Create")

myfile = open("abhi.txt","r")
mydata = myfile.read()
print(mydata)



