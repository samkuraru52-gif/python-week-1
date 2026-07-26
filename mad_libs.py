# Mad Libs Game

name = input("Enter a name: ")
adjective = input("Enter an adjective: ")
animal = input("Enter an animal: ")
verb = input("Enter a verb (past tense): ")
place = input("Enter a place: ")
story = (
    f"One sunday morning, {name} found a very {adjective} {animal} "
    f"standing outside the house. Suddenly, it {verb} all the way "
    f"to {place}, leaving everyone completely surprised!"
)
print("\nHere is your Mad Libs story!\n")
print(story)
name = "Naresian"
score = 2.5
print(f"{name} scored {score:.1f} points in the game!")