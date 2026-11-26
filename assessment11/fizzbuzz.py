def fizzbuzz_plus(n):
    if n < 0:
        raise ValueError
    if n == 0:
        return []
    num_list = []
    for i in range(1, n+1):
        result = ""
        if i % 3 == 0 and i % 5 == 0 and i % 7 == 0:
            result += "FizzBuzzBazz"
        elif i % 5 == 0 and i % 7 == 0:
            result += "BuzzBazz"
        elif i % 3 == 0 and i % 5 == 0:
            result += "FizzBuzz"
        elif i % 3 == 0:
            result += "Fizz"
        elif i % 5 == 0:
            result += "Buzz"
        elif i % 7 == 0:
            result += "Bazz"
        else:
            result += str(i)
        num_list.append(result)

    return num_list


print(fizzbuzz_plus(3))
print(fizzbuzz_plus(15))
print(fizzbuzz_plus(21))
print(fizzbuzz_plus(35))
print(fizzbuzz_plus(105))
print(fizzbuzz_plus(4))
print(fizzbuzz_plus(0))