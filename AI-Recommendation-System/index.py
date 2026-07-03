

print("=" * 50)
print("      AI RECOMMENDATION SYSTEM")
print("=" * 50)

recommendations = {
    "technology": [
        "Python Programming",
        "Artificial Intelligence",
        "Machine Learning",
        "Data Science",
        "Cyber Security"
    ],

    "sports": [
        "Football",
        "Cricket",
        "Badminton",
        "Basketball",
        "Chess"
    ],

    "movies": [
        "Interstellar",
        "Avengers",
        "Inception",
        "The Dark Knight",
        "John Wick"
    ],

    "music": [
        "Pop Music",
        "Rock Music",
        "Classical Music",
        "Jazz",
        "Hip-Hop"
    ],

    "books": [
        "Atomic Habits",
        "Rich Dad Poor Dad",
        "The Alchemist",
        "Think and Grow Rich",
        "Deep Work"
    ]
}

print("\nAvailable Categories:")
for category in recommendations:
    print("-", category.title())

choice = input("\nEnter your interest: ").strip().lower()

print("\n" + "=" * 50)

if choice in recommendations:
    print(f"Recommended {choice.title()} Items:\n")

    for i, item in enumerate(recommendations[choice], start=1):
        print(f"{i}. {item}")

else:
    print("Sorry!")
    print("No recommendations found for that category.")

print("=" * 50)
print("Thank you for using AI Recommendation System!")