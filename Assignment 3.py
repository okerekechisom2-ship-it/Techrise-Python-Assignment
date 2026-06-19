"""
Exercise Movie Night Negotiator
Topics: Sets · Lists · Conditions

You and two friends each have a list of 8 movies you actually want to watch. Convert each to a set. Find: movies all three agree on, movies only you want, movies only two people want (and which two), and the best "compromise pick" ranked by most agreed-upon.

Movie Night Negotiator
"""

# My list of movies I like
my_movies = [
    "Avatar", "Titanic", "Avengers", "Frozen",
    "Moana", "Jumanji", "Batman", "Spiderman"
]

# Movies my first friend likes
friend1_movies = [
    "Avatar", "Titanic", "Black Panther", "Frozen",
    "Moana", "Aquaman", "Batman", "Venom"
]

# Movies my second friend likes
friend2_movies = [
    "Avatar", "Titanic", "Avengers", "Frozen",
    "Moana", "Hulk", "Batman", "Superman"
]

# Change lists into sets so we can compare them easily
my_movies = set(my_movies)
friend1_movies = set(friend1_movies)
friend2_movies = set(friend2_movies)

# Find movies all three of us like
movies_all_three_agree_on = my_movies & friend1_movies & friend2_movies
print(f"The movies all three agree on are {movies_all_three_agree_on}")

# Show all movies I like
print(f"movie only me want {my_movies}")

# Find movies I share with friend 1
movies_only_me_and_my_first_friend_want = my_movies & friend1_movies

# Find movies I share with friend 2
movies_only_me_and_my_second_friend_want = my_movies & friend2_movies

# Find movies friend 1 and friend 2 both