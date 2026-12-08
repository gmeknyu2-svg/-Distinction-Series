ze = []
mi = []
pl = []
na = []

# Set 'number' to whatever you want
# 하고 싶은대로 넘버의 값을 정하세요 야르
number = float('nan')
if number == 0:
    ze.append(number)
elif number < 0:
    mi.append(number)
elif number > 0:
    pl.append(number)
elif number != number:
    na.append(number)

print(ze)
print(mi)
print(pl)
print(na)