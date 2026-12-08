with open('data/08') as f:
    data = f.read().splitlines()

password, start, length = [line.split(": ")[1] for line in data]
start, length = map(int, [start, length])

step = 1
while len(password) < start + length:
    password = password + password[step:2*step+1][::-1]
    step+=1
print(password[start-1:start+length-1])