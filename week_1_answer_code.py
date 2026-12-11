bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percentage (for example 10): "))
people = int(input("Number of people: "))

# Calculations 
tip = bill * tip_percent/100
total = bill + tip
each = total/people

print(f"Tip:, {round(tip, 2)}")
print(f"Total: {round(total, 2)}")
print(f"Each person pays: {round(each, 2)}")

# Comment on the tip size
if tip_percent <= 5:
    print("That is a small tip.")
elif tip_percent >= 15:
    print("That is a normal tip.")
else:
    print("That is a generous tip!")

# ---- 5. TEST AND TRACE: try these and write what you get ------------------------
#   bill 5000, tip 10, people 2   -> each pays 2750
#   bill 0, tip 10, people 1      -> total 0.0
#   bill 5000, tip 10, people 0   -> what happens? A zeroDivisionError Occured
