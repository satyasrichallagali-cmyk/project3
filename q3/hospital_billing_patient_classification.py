
# Hospital Billing and Patient Classification

print("===== HOSPITAL BILLING SYSTEM =====")

name = input("Enter patient name: ")
age = int(input("Enter patient age: "))

# Input validation
while age < 0:
    print("Invalid age!")
    age = int(input("Enter valid age: "))

consultation = 500
diagnostic = 1000
treatment = 3000

print("\nHospital Charges")
print("Consultation Charge: Rs.", consultation)
print("Diagnostic Charge: Rs.", diagnostic)
print("Treatment Charge: Rs.", treatment)

# Calculate total bill
total_bill = consultation + diagnostic + treatment

print("\nTotal Bill: Rs.", total_bill)

# Apply concession
if age >= 60:
    discount = total_bill * 0.10
    print("Senior Citizen Concession: 10%")
else:
    discount = 0
    print("No concession applicable")

final_bill = total_bill - discount

print("Discount Amount: Rs.", discount)
print("Final Bill: Rs.", final_bill)

# Payment validation
payment = float(input("\nEnter payment amount: Rs."))

while payment < 0 or payment > final_bill:
    print("Invalid payment amount!")
    payment = float(input("Enter valid payment amount: Rs."))

# Patient classification
if payment == final_bill:
    status = "Fully Paid"
    balance = 0

elif payment > 0:
    status = "Partially Paid"
    balance = final_bill - payment

else:
    status = "Payment Pending"
    balance = final_bill

# Display final bill
print("\n===== FINAL PATIENT BILL =====")
print("Patient Name:", name)
print("Patient Age:", age)
print("Total Bill: Rs.", total_bill)
print("Discount: Rs.", discount)
print("Final Bill: Rs.", final_bill)
print("Amount Paid: Rs.", payment)
print("Remaining Balance: Rs.", balance)
print("Patient Classification:", status)

print("\nThank You!")
