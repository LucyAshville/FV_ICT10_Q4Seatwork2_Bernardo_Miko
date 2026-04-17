class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        print(f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}.")

c1 = Classmate("Kristine", "Amethyst", "Math")
c2 = Classmate("Jean", "Amethyst", "Science")
c3 = Classmate("Hariette", "Amethyst", "English")
c4 = Classmate("Jubilee", "Amethyst", "Math")
c5 = Classmate("Vivian", "Amethyst", "History")

classmates = [c1, c2, c3, c4, c5]

print("--- Add a New Classmate ---")
u_name = input("Enter Name: ")
u_section = input("Enter Section: ")
u_subject = input("Enter Favorite Subject: ")

new_classmate = Classmate(u_name, u_section, u_subject)
classmates.append(new_classmate)

print("\n--- Classmate List ---")
for person in classmates:
    person.introduce()