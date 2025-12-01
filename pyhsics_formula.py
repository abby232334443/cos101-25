print("Choose a formula:")
print("a → v = d / t          (Speed)")
print("b → F = m * a          (Force)")
print("c → P = F / A          (Pressure)")
print("d → W = F * d          (Work Done)")
print("e → KE = 1/2 mv^2      (Kinetic Energy)")

choice = input("Enter a, b, c, d, or e: ").lower()

# a → v = d / t
if choice == "a":
    print("\nFormula selected: v = d / t")
    d = float(input("Enter distance (d): "))
    t = float(input("Enter time (t): "))
    v = d / t
    print("Speed =", v, "m/s")

# b → F = m * a
elif choice == "b":
    print("\nFormula selected: F = m * a")
    m = float(input("Enter mass (m): "))
    a = float(input("Enter acceleration (a): "))
    F = m * a
    print("Force =", F, "N")

# c → P = F / A
elif choice == "c":
    print("\nFormula selected: P = F / A")
    F = float(input("Enter force (F): "))
    A = float(input("Enter area (A): "))
    P = F / A
    print("Pressure =", P, "N/m²")

# d → W = F * d
elif choice == "d":
    print("\nFormula selected: W = F * d")
    F = float(input("Enter force (F): "))
    d = float(input("Enter distance (d): "))
    W = F * d
    print("Work Done =", W, "J")

# e → KE = 1/2 mv^2
elif choice == "e":
    print("\nFormula selected: KE = 1/2 mv^2")
    m = float(input("Enter mass (m): "))
    v = float(input("Enter velocity (v): "))
    KE = 0.5 * m * (v ** 2)
    print("Kinetic Energy =", KE, "J")

else:
    print("Invalid option. Please run the program again.")