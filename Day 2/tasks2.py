with open('sampletext.txt','r') as new: # file - filename
    content  = new.read() #reads the content inside new 

print(content) #prints the content of the file

seperated_content = content.split() #this splits the text with space between them 

print(seperated_content) #prints the list of words in the file


no_of_words= len(seperated_content) #gives the number of words in sampletext.txt
print(no_of_words) #prints the number of words in the file
