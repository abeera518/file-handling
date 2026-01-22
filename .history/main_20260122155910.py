file = open('codingal.txt')

print(file.read())

file.close()

file_write = open('codingal.txt', 'w')
file_write.write('Hello, Codingal!')