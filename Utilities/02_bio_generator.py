import textwrap

name = input("Enter your name: ").strip()
profession = input("Enter your profession: ").strip()
passion = input("Enter your passion in one line: ").strip()
emoji = input("Enter your favourite emoji: ").strip()
website = input("Enter your website: ").strip()

print("\nChoose your style: ")
print("1. Simple lines: ")
print("2. Vertical flair: ")
print("3. Emoji Sandwich: ")

style = input("Enter the style(1, 2 or 3): ").strip()

def bio_generator(style):
    if style == "1":
        return f"{emoji} {name} | {profession} \n💡 {passion} \n {website}"
    elif style == "2":
        return f"{emoji}\n {name}\n {profession}🔥\n {passion}\n {website}🔥"
    elif style == "3":
        return f"{emoji * 5}\n{name} - {profession}\n{passion}\n{website}\n{emoji *5}"

bio = bio_generator(style)

print("\n Your Stylish Bio: ")
print("*" * 60)
print(textwrap.dedent(bio))
print("*" * 60)

save = input("Do you want to save this bio in text file? (y/n): ").lower()

if save == "y":
    filename = f"{name.lower().replace(' ', '_')}_bio.text"
    with open(filename, "w", encoding="utf=8") as f:
        f.write(bio)
        print("Your file successfully saved✅")