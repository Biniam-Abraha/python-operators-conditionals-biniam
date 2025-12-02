# TASK 1 – LOGIC OPERATORS
is_student = True
has_job = False
is_on_vacation = True

print("AND:", is_student and has_job)          
print("OR:", is_student or has_job)            
print("NOT:", not is_on_vacation)           


# TASK 2 – LOGIC PRACTICE
is_member = True
has_coupon = False
discount_applies = is_member or has_coupon
print("Discount applies:", discount_applies)

# TASK 3 – BINARY OPERATORS
print("5 & 3 =", 5 & 3)     
print("5 | 3 =", 5 | 3)     
print("5 ^ 3 =", 5 ^ 3)     
print("5 << 1 =", 5 << 1)   
print("5 >> 1 =", 5 >> 1)  


# TASK 4 – BINARY CONVERSIONS
number = 13
binary_string = bin(number)           
back_to_int = int(binary_string, 2)  

print("Number:", number)
print("Binary:", binary_string)
print("Back to int:", back_to_int)


# TASK 5 – LAMBDA OPERATORS

square = lambda x: x * x
sum_two = lambda a, b: a + b
is_even_lambda = lambda n: n % 2 == 0

print("Square of 4:", square(4))
print("Sum of 3 and 5:", sum_two(3, 5))
print("Is 8 even?:", is_even_lambda(8))

# TASK 6 – LAMBDA SORTING

people = [("Alice", 25), ("Bob", 19), ("Eve", 30)]

# sort by age (index 1)
people_sorted = sorted(people, key=lambda person: person[1])

print("Sorted by age:", people_sorted)

# TASK 7 – OPERATOR PRECEDENCE

result_step1 = 2 ** 2           
result_step2 = 3 * result_step1 
result_step3 = result_step2 / 2 
result = 5 + result_step3      

print("Result of 5 + 3 * 2 ** 2 / 2:", result)


# TASK 8 – OPERATORS 1

x = 10
y = 3

print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)
print("x // y =", x // y)
print("x % y =", x % y)
print("x ** y =", x ** y)


# TASK 9 – OPERATORS 2 (BMI)

weight = 70          # kg
height = 1.75        # meters
bmi = weight / (height ** 2)

print("BMI:", bmi)


# TASK 10 – OPERATORS 3

number = 5
number += 10   
number *= 3    
number -= 5    

print("Final number:", number)


# TASK 11 – OPERATORS 4 (swap)

a = 7
b = 3

print("Before swap: a =", a, "b =", b)

a = a + b
b = a - b
a = a - b

print("After swap: a =", a, "b =", b)

# TASK 12 – OPERATORS 5

x = 15
y = 4

print("x // y =", x // y)
print("x % y  =", x % y)
print("(x + y) * (x - y) =", (x + y) * (x - y))

# TASK 13 – OPERATORS 6

a = 10
b = 20
c = 30

average = (a + b + c) / 3
print("Average:", average)


# TASK 14 – OPERATORS 7 (checkout)

price_a = 4.99
price_b = 7.49
tax = 0.12   # 12%

subtotal = price_a + price_b
total = subtotal * (1 + tax)

print("Subtotal:", subtotal)
print("Total with tax:", total)


# TASK 15 – OPERATORS 8 (compound interest)

P = 1000      
r = 0.05       # 5% interest
t = 3          # years

A = P * (1 + r) ** t
print("Amount after 3 years:", A)


# TASK 16 – CASTING

s_int = "123"
s_float = "45.9"
n_int = 100

converted_int = int(s_int)
converted_float = float(s_float)
converted_str = str(n_int)

print(converted_int, type(converted_int))
print(converted_float, type(converted_float))
print(converted_str, type(converted_str))


# TASK 17 – CASTING PRACTICE

age_str = "30"         
age_int = int(age_str)
age_plus_5 = age_int + 5

print("Age now:", age_int, "| In 5 years:", age_plus_5)

# TASK 18 – ROUNDING

value = 4.456

rounded_int = round(value)        
rounded_1_dec = round(value, 1)   
rounded_2_dec = round(value, 2)  

print("Rounded int:", rounded_int)
print("Rounded 1 dec:", rounded_1_dec)
print("Rounded 2 dec:", rounded_2_dec)

# TASK 19 – ROUNDING PRACTICE

values = [4.67, 5.12, 3.49]
rounded_values = [round(v, 1) for v in values]

print("Rounded list to 1 decimal:", rounded_values)


# TASK 20 – CONDITIONAL STATEMENTS BASIC

score = 78

if score >= 50:
    print("Pass")
else:
    print("Fail")

# TASK 21 – CONDITIONAL CHAINS

temperature = 18

if temperature < 0:
    print("Freezing")
elif 0 <= temperature <= 15:
    print("Cold")
elif 16 <= temperature <= 25:
    print("Warm")
else:
    print("Hot")


# TASK 22 – CONDITIONAL & OPERATORS

age = 20
has_id = True

if age >= 18 and has_id:
    print("Allowed into the club")
else:
    print("Entry denied")


# TASK 23 – NESTED CONDITIONALS

income = 3200
credit_score = 710

if income >= 3000:
    if credit_score >= 700:
        print("Loan approved")
    else:
        print("Loan rejected: credit score too low")
else:
    print("Loan rejected: income too low")


# TASK 24 – MINI PROJECT – CONDITIONALS

correct_username = "biniam"
correct_password = "develhope123"

entered_username = "biniam"     
entered_password = "develhope123"

if entered_username == correct_username:
    if entered_password == correct_password:
        print("Login successful")
    else:
        print("Wrong password")
else:
    print("Unknown username")

# TASK 25 – COMBINED OPERATORS

num1 = 8
num2 = 3

print("num1 + num2 =", num1 + num2)
print("num1 - num2 =", num1 - num2)
print("num1 * num2 =", num1 * num2)
print("num1 / num2 =", num1 / num2)
print("num1 // num2 =", num1 // num2)
print("num1 % num2 =", num1 % num2)
print("num1 ** num2 =", num1 ** num2)

print("num1 is even:", num1 % 2 == 0)
print("num2 is even:", num2 % 2 == 0)


# TASK 26 – BINARY + LAMBDA

numbers = [3, 5, 12, 7]

double = lambda x: x * 2
doubled_numbers = [double(n) for n in numbers]

binaries = [bin(n) for n in numbers]

print("Original numbers:", numbers)
print("Doubled numbers:", doubled_numbers)
print("Binary forms:", binaries)


# TASK 27 – STRING + LOGIC + CASTING

year_of_birth_str = "2005"    
current_year = 2025

year_of_birth = int(year_of_birth_str)
age = current_year - year_of_birth

if age < 18:
    status = "Minor"
else:
    status = "Adult"

print("Age:", age, "| Status:", status)


# TASK 28 – OPERATOR PRECEDENCE

result_28 = (10 + 3 * 5) ** 2 / (4 % 3 + 1)
print("Result of (10 + 3 * 5)**2 / (4 % 3 + 1):", result_28)


# TASK 29 – CONDITIONAL CALCULATOR

number1 = 10
number2 = 5
operator = "*"    

if operator == "+":
    calc_result = number1 + number2
elif operator == "-":
    calc_result = number1 - number2
elif operator == "*":
    calc_result = number1 * number2
elif operator == "/":
    calc_result = number1 / number2
else:
    calc_result = "Unknown operator"

print("Calculator:", number1, operator, number2, "=", calc_result)


# TASK 30 – MINI PROGRAM

# variables
item_price = 19.99
item_quantity = 2
discount_rate = 0.10
customer_name = "Biniam"

# operators
subtotal = item_price * item_quantity
discount_amount = subtotal * discount_rate
total_after_discount = subtotal - discount_amount

# lambda
format_money = lambda x: round(x, 2)

# logic + conditionals
is_big_order = subtotal > 30

# rounding
total_rounded = format_money(total_after_discount)

# summary
summary = (
    f"Customer: {customer_name}\n"
    f"Subtotal: {format_money(subtotal)}\n"
    f"Discount applied: {is_big_order}\n"
    f"Total after discount: {total_rounded}"
)

print(summary)



# END