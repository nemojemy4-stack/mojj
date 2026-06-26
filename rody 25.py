def calculator(num1,num2,aperation):
    if aperation == "add":
        return num1 + num2
    elif aperation == "subtract":
        return num1 - num2
    elif aperation == "multiply":
        return num1 * num2
    elif aperation == "divide":
        return num1 / num2
print(calculator(4, 7, "add"))
print(calculator(6, 9, "subtract"))
print(calculator(1, 9, "multiply"))
print(calculator(16, 2, "divide"))
