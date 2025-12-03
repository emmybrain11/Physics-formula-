print("PHYSICS FORMULA CALCULATOR")
print("---------------------------")
print("Choose a formula:")
print("A > Speed = Distance / Time")
print("B > Force = Mass * Acceleration")
print("C > Work = Force * Distance")
print("D > Kinetic Energy = 0.5 * Mass * Velocity^2")
print("E > Ohm's Law: Voltage = Current * Resistance")

choice = input("\nEnter your choice (A, B, C, D, or E): ").upper()

if choice == "A":
    print("\nYou selected: Speed = Distance / Time")
    d = float(input("Enter distance (meters): "))
    t = float(input("Enter time (seconds): "))
    if t == 0:
        print("Time cannot be zero!")
    else:
        speed = d / t
        print("Speed =", speed, "m/s")

elif choice == "B":
    print("\nYou selected: Force = Mass * Acceleration")
    m = float(input("Enter mass (kg): "))
    a = float(input("Enter acceleration (m/s^2): "))
    force = m * a
    print("Force =", force, "Newtons")

elif choice == "C":
    print("\nYou selected: Work = Force * Distance")
    f = float(input("Enter force (N): "))
    d = float(input("Enter distance (m): "))
    work = f * d
    print("Work =", work, "Joules")

elif choice == "D":
    print("\nYou selected: Kinetic Energy = 0.5 * Mass * Velocity^2")
    m = float(input("Enter mass (kg): "))
    v = float(input("Enter velocity (m/s): "))
    ke = 0.5 * m * (v ** 2)
    print("Kinetic Energy =", ke, "Joules")

elif choice == "E":
    print("\nYou selected: Voltage = Current * Resistance")
    i = float(input("Enter current (Amperes): "))
    r = float(input("Enter resistance (Ohms): "))
    v = i * r
    print("Voltage =", v, "Volts")

else:
    print("Invalid choice! Please run the program again.")
