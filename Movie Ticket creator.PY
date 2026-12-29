print("===== Welcome to the Ambience Movie theatre =====")
print("Which movie do you want to watch? These are the movies which are available:\n 1.Minions and monsters \n 2.Avengers Doomsday \n 3.Dune:Part three \n 4.Jumanji:Open world \n 5.Miachel \n 6.Ramayana")

movie_option = int(input("Enter the option (name only):"))

if movie_option == "Minions and monsters":
    print("Nice option!!")
elif movie_option == "Avengers Doomsday":
    print("Nice option!!")
elif movie_option == "Dune:Part three":
    print("Nice option!!")
elif movie_option == "Jumanji:Open world":
    print("Nice option!!")
elif movie_option == "Miachel":
    print("Nice option!!")
elif movie_option == "Ramayana":
    print("Nice option!!")

num_seats = int(input("Enter the number of seats:"))
print("Done! tickets booked!!")

food_court = int(input("Would you like to have some food(yes or no):"))

if food_court == "yes":
    print("For the food please go staraight and take a left there is a food court.")
elif food_court == "no":
    print("Enjoy your movie!!")

print("===== Your Complete information =====")
print("Movie name:",movie_option)
print("number of seats:",num_seats)