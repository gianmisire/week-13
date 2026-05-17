tA = (90, 90, 90, 90)

status = True
for nilai in tA:
    if nilai != tA[0]:
        status = False
        break

print(status)