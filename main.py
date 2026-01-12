with open('Codingal.txt', 'w') as file:
    file.write("Hi! I am azan and im 13 years old.")
file.close()

with open('Codingal.txt', 'r') as file:
    data = file.readline()
    print("Words in this file are...")
    for line in data:
        word = line.split()
        print(word)
file.close()