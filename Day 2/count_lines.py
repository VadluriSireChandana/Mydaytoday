with open('sampletext.txt','r') as new: # file - filename
    content  = new.read() #reads the content inside new

no_of_line = content.split('\n')
no_of_lines_check = content.splitlines()

print(len(no_of_line)) #prints the number of lines in the file
print(len(no_of_lines_check)) #prints the number of lines in the file using splitlines()