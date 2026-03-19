def BMICalc():
    berat = int(input("Masukkan berat badan mu dalam satuan Kg : "))
    tinggi = float(input("Masukkan tinggi badan mu dalam satuan Meter: "))

    BMI = berat / (tinggi * tinggi)

    if BMI < 18.5:
        print("Kurus")
    elif BMI >= 18.5 and BMI < 25:
        print("Normal")
    elif BMI > 25 and BMI < 30:
        print("Gemuk")
    else:
        print("Obesitas")

BMICalc()