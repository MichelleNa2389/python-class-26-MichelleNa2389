
#CS 31 Lab Activity 6.2
# Michelle Najera
# November 4, 2026

#C.R.U.D
#C-create
#R-read
#U-update - missing this step in this program
#D- delete

def list(movie_list):
    if len(movie_list) == 0:
        print("There are no movies in the list.\n")
        return
    else:
        for i, movie in enumerate(movie_list, start=1):
            print(f"{i}. {movie[0]} ({movie[1]}) ${movie[2]}")
        print()

def find_by_year(movie_list):
    year = int(input("Year: "))
    found_match = False # set flag for matches (boolean value)
    for movie in movie_list:
        if movie[1] ==year:
            print(f"{movie[0]} was released in {year}" )
            found_match = True
    if  found_match == False:
        print(f"No movies were released in {year}.\n")
    print()



def add(movie_list):
    name = input("Name: ")
    year = int(input("Year: "))
    price = float(input("price: "))
    movie = [name, year, price]
    movie_list.append(movie)
    print(f"{movie[0]} was added.\n")

#find doesnt work with added movies b/c the year is stored as a string not a intiger
# list: "movie", "year", "price" instead of "movie", year, price
#this is why we convert the year to an integer when adding a movie
    
def delete(movie_list):
    number = int(input("Number: "))
    if number < 1 or number > len(movie_list):
        print("Invalid movie number.\n")
    else:
        movie = movie_list.pop(number-1)
        print(f"{movie[0]} was deleted.\n")

def display_menu():
    print()
    print("- - - COMMAND MENU - - -")
    print("list - List all movies")
    print("find - Find movie by year")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program")
    print("- - - - - - - - - - - - -")
    print()
def main():
    movie_list = [["Monty Python and the Holy Grail", 1975, 9.99],
                  ["On the Waterfront", 1954, 8.99],
                  ["Cat on a Hot Tin Roof", 1958, 10.99]]
    
    display_menu()
    
    while True:        
        command = input("Command: ")
        print()
        if command.lower() == "list":
            list(movie_list)
        elif command.lower() == "find":
            find_by_year (movie_list)
        elif command.lower() == "add":
            add(movie_list)
        elif command.lower() == "del":
            delete(movie_list)
        elif command.lower() == "exit":
            break
        else:
            print("Not a valid command. Please try again.\n")
    print("Bye!")
    print()

if __name__ == "__main__":
    main()


