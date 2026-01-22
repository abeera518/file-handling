file = open('codingal.txt')

print(file.read())

file.close()

file_write = open('codingal.txt', 'w')
file_write.write('file in write mode.....')
file_write. write("hi! I am penguin.I am 1 yr old.")
file_write.close()

file_append = open('codingal.txt', 'a')
file_append.write('\nfile in append mode.....')
file_append.write("\nI am a penguin. I am 1 yr old.")
file_append.close()