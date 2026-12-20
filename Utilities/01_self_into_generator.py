import datetime

name = input("What is your name?: ").strip()
age = int(input("How old are you?(in numbers): ").strip())
city = input("Which city do you live in?: ").strip()
profession = input("What is your profession?: ").strip()
hobby = input("What is your hobby?: ").strip()

intro_msg = (
    f"Hello! My name is {name}, I'm {age} years old and live in {city}.\n"
    f"I work as a {profession} and I absolutely enjoy {hobby} in my free time.\n"
    f"Nice to meet you!"
)

current_date = datetime.date.today().isoformat()

intro_msg += f"\nLogged on: {current_date}"

border = "*" * 100

final_output = f"{border}\n{intro_msg}\n{border}"

print("\n" + final_output)