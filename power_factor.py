print("Power Factor Calculator")

real_power = float(input("Enter real power (P) in watts: "))
apparent_power = float(input("Enter apparent power (S) in VA: "))

if apparent_power == 0:
    print("Apparent power cannot be zero.")
else:
    power_factor = real_power / apparent_power

    print("Power Factor =", round(power_factor, 3))

    if power_factor > 1:
        print("Invalid values: Power factor cannot be greater than 1.")
    elif power_factor == 1:
        print("Power factor is Unity.")
    else:
        print("Power factor is less than unity.")
