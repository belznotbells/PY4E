def computepay(hrs, rate):
    week = 40
    if hrs <= 40:
        pay = hrs * rate
    else:
        reg = (40 * rate)
        ot = (hrs - week)
        otpayrate = rate * 1.5
        ot_total = ot * otpayrate
        pay = reg + ot_total
    return pay

# hrs = input("Enter Hours:")
# p = computepay(10, 20)
hrs = float(input("Enter Hours: "))
rate = float(input("Enter Rate: "))
print("Pay", computepay(hrs, rate))