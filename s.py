def even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

def fizz_buzz(n):
    r=[]
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            r.append("FizzBuzz")
        elif i % 3 == 0:
            r.append("Fizz")
        elif i % 5 == 0:
            r.append("Buzz")
        else:
            r.append(str(i))
    return r