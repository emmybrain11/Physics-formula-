
print("Physics Whiteboard Menu: Pick wisely, hacker! 🚀")

formulas = {
    "a": "v = u + at  (1st motion eq – velocity magic!)",
    "b": "s = ut + ½at²  (2nd – distance doozy!)",
    "c": "v² = u² + 2as  (3rd – speed squared showdown!)",
    "d": "F = ma  (Newton's punch – force = mass × accel!)",
    "e": "W = mg  (Weight = mass × gravity, g=9.81 m/s²)"
}

while True:
    print("\n═" * 35)
    print("   MENU: a-e or 'x' to bail")
    print("═" * 35)
    for key in formulas:
        print(f"  [{key.upper()}] {formulas[key]}")
    print("═" * 35)

    pick = input("\nYour choice? → ").lower().strip()

    if pick == 'x':
        print("Catch ya later – go derive something wild!")
        break
    elif pick in formulas:
        print(f"\n🎯 {pick.upper()} unlocked: {formulas[pick]}")
        input("Hit Enter for more chaos...")
    else:
        print("\n❌ Whoa, wrong input detected! (Numbers? Extra letters? Nah.)")
        print("Go back, check that keystroke – try a-e only!")
        input("Enter to retry...")
