smallest = None
largest = None
while True :
    sval = input('Enter a Number: ')
    if sval == 'done' :
        break
    try:
        fval = int(sval)
        if smallest is None or fval < smallest:
            smallest = fval
        elif largest is None or fval > largest:
            largest = fval
    except:
        print('Invalid input')
        continue

print('Maximum is',largest)
print('Minimum is',smallest)
