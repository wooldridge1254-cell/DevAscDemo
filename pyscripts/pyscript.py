import random


def main():
	name = input("What's your name, space explorer? ").strip() or "Mysterious Stranger"
	planets = ["Marshmallow-7", "Disco Jupiter", "The Planet of Unfinished Snacks"]
	treasures = ["a tiny crown for your houseplant", "an intergalactic grilled cheese", "three extremely confident spoons"]
	missions = ["teach a moon to yodel", "find the galaxy's comfiest chair", "befriend a suspiciously polite asteroid"]

	print(f"\n🚀 Welcome aboard, {name}! Your totally official space mission:")
	print(f"Visit {random.choice(planets)}, collect {random.choice(treasures)},")
	print(f"and {random.choice(missions)}. Good luck, captain! 🪐")


if __name__ == "__main__":
	main()
print("DevAsc practice")