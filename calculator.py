def calculator():
    print("=" * 40)
    print("   🧮  Simple Calculator in Python")
    print("=" * 40)

    while True:
        try:
            # گرفتن اعداد از کاربر
            num1 = float(input("\nEnter first number:  "))
            num2 = float(input("Enter second number: "))
            # منوی انتخاب عملیات
            print("\nChoose the operation")
            print("1. Addition(+)")
            print("2. Subtraction(-)")
            print("3. Multyplication(*)")
            print("4. Devision(/)")
            print("0. Exit")
            choice = input("\nYour choice:  ")
           
            
            # انجام عملیات بر اساس انتخاب
            if choice == "1":
                result = num1 + num2
                print(f"\n✅ Result:  {num1} + {num2} = {result}")

            elif choice == "2":
                result = num1 - num2
                print(f"\n✅ Result:  {num1} - {num2} = {result}")

            elif choice == "3":
                result = num1 * num2
                print(f"\n✅ Result: {num1} × {num2} = {result}")

            elif choice == "4":
                if num2 == 0:
                    print("\n❌ Error, devision by zero is not possible")
                else:
                    result = num1 / num2
                    print(f"\n✅ Result:  {num1} ÷ {num2} = {result}")

            elif choice == "0":
                print("\n👋 Good bye!")
                break

            else:
                print("\n❌ Invalid choice please choose from 1 to 4 or zero.")

        except ValueError:
            print("\n❌ Error, please enter anumber.")


# اجرای برنامه
if __name__ == "__main__":
    calculator()
