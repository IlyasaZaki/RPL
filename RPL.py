a = [["kopi", 10000], ["teh", 8000], ["roti", 12000]]
b = []

def x():
    for i in a:
        print(i)

def y():
    n = input()
    m = input()
    j = int(input())
    h = 0
    for k in a:
        if k[0] == m:
            h = k[1]
    t = h * j
    b.append([n, m, j, t])

def z():
    for i in b:
        print(i)

while True:
    print("1\n2\n3\n4")
    c = input()
    if c == "1":
        x()
    elif c == "2":
        y()
    elif c == "3":
        z()
    else:
        break