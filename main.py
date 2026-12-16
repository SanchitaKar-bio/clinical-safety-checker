import dose_check

while True:
    print("\n--- Clinical Health & Safety Checker ---")
    print("1. Check Drug Interaction")
    print("2. Check Paracetamol Dosage")
    print("3. Check Ibuprofen Dosage")
    print("4. Check Fever")
    print("5. Check Resting Heart Rate")
    print("6. Exit")

    choice = input("Choose an option (1-6): ").strip()

    if choice == "1":
        
        print(dose_check.clean_name())

    elif choice == "2":
        
        print(dose_check.check_paracetamol_dose())

    elif choice == "3":
        
        print(dose_check.check_ibuprofen_dose( ))

    elif choice == "4":
            
            print(dose_check.check_fever())

    
    elif choice == "5":
       
        print(dose_check.check_heart_rate())

    elif choice == "6":
        print("Exiting program. Stay healthy!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 5.")
