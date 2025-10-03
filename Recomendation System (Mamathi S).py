movies = [
    {"title": "The Matrix", "genre": "Action Sci-Fi", "description": "A computer hacker learns about the true nature of reality and his role in the war."},
    {"title": "John Wick", "genre": "Action Thriller", "description": "An ex-hitman seeks vengeance after gangsters kill his dog."},
    {"title": "The Notebook", "genre": "Romance Drama", "description": "A young couple falls in love, but circumstances pull them apart."},
    {"title": "Titanic", "genre": "Romance Drama", "description": "A romance blossoms aboard the ill-fated RMS Titanic."},
    {"title": "Avengers", "genre": "Action Sci-Fi", "description": "Earth's mightiest heroes must unite against an alien threat."},
    {"title": "Iron Man", "genre": "Action Sci-Fi", "description": "A billionaire builds a high-tech suit to fight evil."},
    {"title": "Inception", "genre": "Sci-Fi Thriller", "description": "A thief who steals secrets through dreams is given a task to plant an idea."},
    {"title": "Interstellar", "genre": "Sci-Fi Drama", "description": "A team travels through a wormhole in search of a new home for humanity."},
    {"title": "The Conjuring", "genre": "Horror Thriller", "description": "Paranormal investigators help a family terrorized by dark forces."},
    {"title": "Annabelle", "genre": "Horror", "description": "A possessed doll brings horror to its owners."}
]

ratings = {
    "User1": {"The Matrix": 5, "John Wick": 5, "Titanic": 0, "Avengers": 5, "Inception": 4, "The Notebook": 0},
    "User2": {"The Matrix": 4, "John Wick": 0, "Titanic": 0, "Avengers": 5, "Inception": 4, "The Notebook": 0},
    "User3": {"The Matrix": 0, "John Wick": 4, "Titanic": 5, "Avengers": 0, "Inception": 0, "The Notebook": 5},
    "User4": {"The Matrix": 0, "John Wick": 0, "Titanic": 4, "Avengers": 0, "Inception": 0, "The Notebook": 4},
    "User5": {"The Matrix": 5, "John Wick": 4, "Titanic": 0, "Avengers": 4, "Inception": 5, "The Notebook": 0}
}

def simple_similarity(desc1, desc2):
    words1 = set(desc1.lower().split())
    words2 = set(desc2.lower().split())
    return len(words1 & words2) 

def content_based_recommendation(movie_title):
    movie = next((m for m in movies if m["title"].lower() == movie_title.lower()), None)
    if not movie:
        print("\nMovie not found in database.")
        return

    similarities = []
    for m in movies:
        if m["title"] == movie["title"]:
            continue
        score = simple_similarity(movie["description"] + " " + movie["genre"],
                                  m["description"] + " " + m["genre"])
        similarities.append((score, m))

    similarities.sort(reverse=True, key=lambda x: x[0])
    recommendations = [m for score, m in similarities if score > 0]

    if not recommendations:
        print(f"\nNo similar movies found for '{movie['title']}'.")
        return

    print(f"\nBecause you liked '{movie['title']}', you might also enjoy:")
    for m in recommendations[:5]:
        score = simple_similarity(movie["description"] + " " + movie["genre"],
                                  m["description"] + " " + m["genre"])
        print(f"- {m['title']} ({m['genre']}) — Similarity score: {score}")

def collaborative_recommendation(user):
    if user not in ratings:
        print("\nUser not found.")
        return

    user_ratings = ratings[user]
    avg_ratings = {}

    for movie in user_ratings:
        if user_ratings[movie] == 0:
            total = sum(ratings[u][movie] for u in ratings if ratings[u][movie] > 0)
            count = sum(1 for u in ratings if ratings[u][movie] > 0)
            avg_ratings[movie] = total / count if count > 0 else 0

    recommendations = sorted(avg_ratings.items(), key=lambda x: x[1], reverse=True)
    if not recommendations:
        print("\nNo recommendations available for you at this time.")
        return

    print(f"\nRecommended for {user}:")
    for movie, score in recommendations[:5]:
        print(f"- {movie} (Predicted rating: {round(score,1)}/5)")

def show_movie_list():
    print("\nAvailable movies:")
    for m in movies:
        print(f"- {m['title']} ({m['genre']})")

def main():
    while True:
        print("\n===== MOVIE RECOMMENDATION SYSTEM =====")
        print("1. Content-Based Recommendation")
        print("2. Collaborative Filtering Recommendation")
        print("3. Show Movie List")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            show_movie_list()
            movie_title = input("Enter a movie you like: ").strip()
            content_based_recommendation(movie_title)
        elif choice == "2":
            print("\nAvailable users:", ", ".join(ratings.keys()))
            user = input("Enter a user (e.g., User1): ").strip()
            collaborative_recommendation(user)
        elif choice == "3":
            show_movie_list()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
