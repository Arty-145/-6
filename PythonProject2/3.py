col1 = int(input())
row1 = int(input())
col2 = int(input())
row2 = int(input())

color1 = (col1 + row1) % 2
color2 = (col2 + row2) % 2

if color1 == color2:
    print("YES")
else:
    print("NO")