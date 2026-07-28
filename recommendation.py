movies = {
    "action": [
        "Pushpa",
        "Salaar",
        "RRR",
        "Akhanda",
        "Guntur Kaaram"
    ],

    "comedy": [
        "Jathi Ratnalu",
        "F2",
        "MAD",
        "DJ Tillu",
        "Brochevarevarura"
    ],

    "romance": [
        "Sita Ramam",
        "Geetha Govindam",
        "Majili",
        "Hi Nanna",
        "Ye Maaya Chesave"
    ],

    "family": [
        "Seethamma Vakitlo Sirimalle Chettu",
        "Bommarillu",
        "Shatamanam Bhavati",
        "Sankranthiki Vasthunnam",
        "A Aa"
    ],

    "thriller": [
        "HIT",
        "HIT 2",
        "Agent Sai Srinivasa Athreya",
        "Evaru",
        "Kshanam"
    ],

    "horror": [
        "Masooda",
        "Virupaksha",
        "Raju Gari Gadhi",
        "Raju Gari Gadhi 2",
        "Pindam"
    ]
}

print("======================================")
print(" TELUGU MOVIE RECOMMENDATION SYSTEM ")
print("======================================")

while True:

    print("\nAvailable Categories:")
    print("1. Action")
    print("2. Comedy")
    print("3. Romance")
    print("4. Family")
    print("5. Thriller")
    print("6. Horror")
    print("Type 'exit' to quit")

    choice = input("\nEnter your favourite category: ").lower()

    if choice == "exit":
        print("\nThank you for using the Recommendation System!")
        break

    elif choice in movies:
        print("\nRecommended Movies:\n")

        for movie in movies[choice]:
            print("•", movie)

    else:
        print("\nInvalid category! Please try again.")