def c_to_k(c):
    return c+273.15
def c_to_f(c):
    return (9/5)*c+32
def f_to_c(f):
    return (f-32)*(5/9)
def k_to_c(k):
    return k-273.15
def f_to_k(f):
    return f_to_c(f)+273.15
def k_to_f(k):
    return (9/5)*k_to_c(k)+32

print("---Temprature Converter---")
print("Available unit: Celsius(c), Fahrenheit(f), Kelvin(k)")
temp=input("Enter the current uint (k,f,c): ")

if temp=="c":
    c=float(input("Enter the temperature in Celsius: "))
    x=input("Enter the unit to convert to (k,f): ")
    if x=="k":
        print(c_to_k(c))
    elif x=="f":
        print(c_to_f(c))
    else:
        print("Invalid option,please try again")
elif temp=="f":
    f=float(input("Enter the temperature in Fahrenheit: "))
    x=input("Enter the unit to convert to (c,k): ")
    if x=="c":
        print(f_to_c(f))
    elif x=="k":
        print(f_to_k(f))
    else:
        print("Invalid option,please try again")
elif temp=="k":
    k=float(input("Enter the temperature in kelvin: "))
    x=input("Enter the unit to convert to (c,f) :")
    if x=="c":
        print(k_to_c(k))
    elif x=="f":
        print(k_to_f(k))
    else:
        print("Invalid option,please try again")
else:
    print("Invalid option,please try again")
