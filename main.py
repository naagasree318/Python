from datetime import datetime
from pathlib import Path

from coupons import  CouponBook
from errors import (
    CouponAlreadyUsedError,
    CouponError,
    ExpiredCouponError,
    InvalidCouponError,
)


HOSTEL_FILE = Path(__file__).with_name("hostel.txt")


def save_output(message: str) -> None:
    """Append a timestamped input/result record to hostel.txt."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(HOSTEL_FILE, "a", encoding="utf-8") as file:
            file.write(f"{message} | {timestamp}  \n")
    except OSError as error:
        print(f"Could not save the result to hostel.txt: {error}")


def main() -> None:
    book = CouponBook()
    print("=========================================")
    print("HOSTEL DISCOUNT CODE CHECKER")
    print("=========================================")
    print("This program allows you to add and check sibling fee-concession codes.")

    while True:
        print("\n1. Add a new code")
        print("2. Check and redeem a code")
        print("3. Quit")
        choice = input("Choose 1, 2, or 3: ").strip()
        discount = "10% sibling fee-concession code"
        
        if choice == "1":
            code = input("Enter the new code: ").strip()
            if not code:
                message = "Invalid,Code cannot be empty."
                print(message)
                save_output(message)
                continue 
            expiry = input("Enter expiry date (YYYY-MM-DD): ").strip()
            if not expiry:
                message = "Invalid,Expiry date cannot be empty."
                print(message)
                save_output(message)
                continue
            print(f"discount description: {discount}")

            if expiry < datetime.now().strftime("%Y-%m-%d"):
                print("The coupon has already expired.")
                message = f"'{code}': The coupon has already expired."
                save_output(message)
                continue
            try:
                book.add_coupon(code, expiry, discount)
            except ValueError as error:
                message = f"Could not add code '{code}': {error}"
                print(message)
            else:
                message = f"Added code '{code}' with expiry {expiry} and discount: {discount}"
                print("Sibling fee-concession coupon has been applied successfully.")
            print("-----------------------------------------------------------------")
            save_output(message)

        elif choice == "2":
            code = input("Enter the code to check: ").strip().upper()   
            
            try:
                coupon = book.get_coupon(code)
            except InvalidCouponError as error:
                message = f"Code '{code}': {error}"
                message = f"Code '{code}': {error}"
                save_output(message)
                print(error)
            except ExpiredCouponError as error:
                message = f"Code '{code}': {error}"
                save_output(message)
                print(error)
            except CouponAlreadyUsedError as error:
                message = f"Code '{code}': {error}"
                save_output(message)
                print(error)
            except CouponError as error:
                message = f"Code '{code}': Could not be checked: {error}"
                save_output(message)
                print(message)
            
            else:
                status = coupon.status.title()
                details = (
                    f"Code: {coupon.code}\n"
                    f"Discount: {coupon.discount}\n"
                    f"Expiry: {coupon.expiry.isoformat()}\n"
                    f"Status: {status}"
                )

                print("\n-----Coupon details-----")
                print(details)

                if coupon.status == "used":
                    message = f"{details} | Result: already used"
                    print("The given code has already been used.")
                else:
                    try:
                        book.redeem(code)
                    except ExpiredCouponError as error:
                        message = f"{details} | Result: {error}"
                        print(error)
                    else:
                        message = (
                            f"{details} | Result: accepted; "
                            "status is now Used for this run"
                          ) 
                        print("Now the given code is marked as used.")
                 
                print("----------------------------------------------------------------")
                
                save_output(message)

        elif choice == "3":
            save_output("Program closed.")
            print("Thank you. Session results were appended to hostel.txt.")
            break

        else:
            message = f"Invalid menu choice: {choice}"
            print("Choice shouldn't be empty or other than 1, 2, or 3.")
            print("Please choose 1, 2, or 3.")
            save_output(message)


if __name__ == "__main__":
    main()
