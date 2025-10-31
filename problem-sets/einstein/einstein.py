while True:
    try:
        m = int(input("m: ").strip())
        break
    except ValueError:
        print("Invalid input. Please enter an integer.") 

E = m * 300000000**2
print(f"E: {E}")