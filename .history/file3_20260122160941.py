file = open("codingal.txt", "r")
counter = 0

content = file.read()

colist = content.split("\n")
for i in colist:
    
    counter += 1