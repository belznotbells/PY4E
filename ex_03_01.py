# This first line is provided for you

hrs = float(input("Enter Hours: "))
rate = float(input("Enter Rate: "))
week = 40
if hrs <= 40:
    pay = hrs * rate
else:
    reg = (40 * rate)
    ot = (hrs - week)
    otpayrate = rate * 1.5
    ot_total = ot * otpayrate
    pay = reg + ot_total

print(f"Pay: {pay}")