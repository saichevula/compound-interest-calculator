#code to calculate how total interest % from inputs
# equation for calculation:   = P(1 + r/n)^(nt)
'''
P = principal (starting amount)
r = annual interest rate (as a decimal)
n = how many times per year interest compounds (monthly = 12, yearly = 1, daily = 365)
t = time in years
A = final amount
'''
print("Welcome to your interest calculator!")
print("Fill out the questions below in order to proceed:")
P = float(input("Starting amount of money: "))
R = float(input("annual rate(input as decimal): "))
N = float(input("How many times PER YEAR does the interest compund: "))
T = float(input("How many years: "))

#Actual calculation:
A = P * (1 + (R/N))**(N*T)
print(f"After {T} years, at a rate of {R} the principal, {P}, becomes {A:.2f} dollars")