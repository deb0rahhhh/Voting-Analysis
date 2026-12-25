import csv

file = 'FullDataFor2024.csv'  # The data file being used

# MP Class Definition
class MP:
    def __init__(self, first_name, last_name, gender, country, region, party, votes):
        self.first_name = first_name.strip() # attributes of the MP description
        self.last_name = last_name.strip()
        self.gender = gender.strip()
        self.country = country.strip()
        self.region = region.strip()  
        self.party = party.strip()
        self.votes = votes

    def __str__(self):
        # Showing the attributes when displaying the MP details (will be printed out)
        return f"{self.first_name} {self.last_name} | Gender: {self.gender} | Party: {self.party} | Votes: {self.votes} | Country: {self.country} | Region: {self.region}"

        # what I want my functions to do
    def find_mp(self, first_name, last_name):
        """Search for an MP by first and last name."""
        if self.first_name.lower() == first_name.lower() and self.last_name.lower() == last_name.lower():
            return self
        return None

    def find_by_party(self, party, all_mps):
        """Find MPs in the same party."""
        return [mp for mp in all_mps if mp.party.lower() == party.lower()]

    def find_by_country(self, country, all_mps):
        """Find MPs from the same country."""
        return [mp for mp in all_mps if mp.country.lower() == country.lower()]


# Constituency Class Definition
class Constituency:
    def __init__(self, name, region, country):
        self.name = name.strip()
        self.region = region.strip()
        self.country = country.strip()
        self.mps = []  # List to store MPs in this constituency

    # what I want my functions to do under CONSTITUENCY
    def add_mp(self, mp):
        """Add MP to the constituency."""
        self.mps.append(mp)

    def total_votes(self):
        """Calculate the total votes in this constituency."""
        return sum(mp.votes for mp in self.mps)

    def average_votes(self):
        """Calculate the average votes per MP in this constituency."""
        if not self.mps:
            return 0
        return self.total_votes() / len(self.mps)

    def gender_distribution(self):
        """Calculate the gender distribution among MPs."""
        male_count = sum(1 for mp in self.mps if mp.gender.lower() == 'male')
        female_count = sum(1 for mp in self.mps if mp.gender.lower() == 'female')
    
        return {
            "Male": male_count,
            "Female": female_count, 
        }

    def number_of_mps(self):
        """Return the number of MPs in this constituency."""
        return len(self.mps)

    def highest_voted_mp(self):
        """Find the MP with the highest number of votes."""
        if not self.mps:
            return None
        return max(self.mps, key=lambda mp: mp.votes)

    def lowest_voted_mp(self):
        """Find the MP with the lowest number of votes."""
        if not self.mps:
            return None
        return min(self.mps, key=lambda mp: mp.votes)

    # Showing the attributes when displaying the constituency details (will be printed out)
    def __str__(self):
        """String representation of the constituency with the basic stats."""
        total_votes = self.total_votes()
        average_votes = self.average_votes()
        highest_mp = self.highest_voted_mp()
        lowest_mp = self.lowest_voted_mp()
        gender_dist = self.gender_distribution()

        highest_mp_info = f"{highest_mp.first_name} {highest_mp.last_name} with {highest_mp.votes} votes" if highest_mp else "No MPs available"
        lowest_mp_info = f"{lowest_mp.first_name} {lowest_mp.last_name} with {lowest_mp.votes} votes" if lowest_mp else "No MPs available"

        return (f"Constituency Name: {self.name} | Region: {self.region} | Country: {self.country} | Total Votes: {total_votes} | Average Votes per MP: {average_votes:.2f}\n"
                f"Highest Voted MP: {highest_mp_info} | Lowest Voted MP: {lowest_mp_info} | Gender Distribution: Male: {gender_dist['Male']}, Female: {gender_dist['Female']}\n"
                f"Number of MPs: {self.number_of_mps()}")


# Function to load MPs from CSV
def load_mps_from_csv(file):
    mps = []
    constituencies = {}
    try:
        with open(file, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                first_name = row['Member firstname'].strip()
                last_name = row['Member surname'].strip()

                # Pass all the columns from the CSV file
                mp = MP(
                    first_name,
                    last_name,
                    row['Gender'].strip(),
                    row['Country Name'].strip(),
                    row['Region '].strip(),
                    row['First party'].strip(), 
                    int(row['Valid votes'])
                )
                mps.append(mp)

                # Create or update Constituency objects
                constituency_name = row['Constituency name'].strip()
                if constituency_name not in constituencies:
                    constituencies[constituency_name] = Constituency(
                        name=constituency_name,
                        region=row['Region '].strip(),
                        country=row['Country Name'].strip()
                    )
                constituencies[constituency_name].add_mp(mp)
    except FileNotFoundError:
        print(f"Error: The file '{file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return mps, constituencies


# Function to search for an MP by Name
def search_for_mp(mps):
    first_name = input("Enter the first name of the MP: ").strip()
    last_name = input("Enter the last name of the MP: ").strip()
    
    print(f"User input: {first_name} {last_name}")
    
    found_mp = None
    for mp in mps:
        found_mp = mp.find_mp(first_name, last_name)
        if found_mp:
            break  # Stop once we find the first matching MP

    if found_mp:
        print(f"Found MP: {found_mp}")
        show_mp_options(found_mp, mps)  # Show additional options after finding the MP
    else:
        print(f"No MP found with the name {first_name} {last_name}. Please try again or return to the main menu.")


# Show Options after finding an MP
def show_mp_options(mp, all_mps):
    print("\nOptions:")
    print("1. View Other MPs in the Same Party")
    print("2. View Other MPs in the Same Country")
    print("3. Go Back to Find Your MP")

    choice = input("\nPlease select an option: ")
    
    if choice == "1":
        same_party_mps = mp.find_by_party(mp.party, all_mps)
        print(f"\nOther MPs from the party {mp.party}:")
        for m in same_party_mps:
            print(m)  
    elif choice == "2":
        same_country_mps = mp.find_by_country(mp.country, all_mps)
        print(f"\nOther MPs from the country {mp.country}:")
        for m in same_country_mps:
            print(m)  # This will now print country and region too
    elif choice == "3":
        print("Returning to the Find Your MP submenu...")
    else:
        print("Invalid choice! Returning to the Find Your MP submenu.")


# "Find Your MP" Submenu
def find_mp_submenu(mps):
    while True:
        print("\nFind Your MP - Submenu")
        print("1. Search for an MP by Name")
        print("2. Go Back to Main Menu")

        try:
            user_choice = int(input("\nEnter your choice: "))
            if user_choice == 1:
                search_for_mp(mps)  # Call the function to search MP by name
            elif user_choice == 2:
                print("Returning to the main menu...")
                break  # Exit the submenu and go back to the main menu
            else:
                print("Invalid choice! Please select either 1 or 2.")
        except ValueError:
            print("Error: Invalid input. Please enter a number.")


# "Display Constituency Information" Submenu
def constituency_menu(constituencies):
    while True:
        print("\nConstituency Options:")
        print("1. View detailed constituency information")
        print("2. Return to main menu")

        choice = input("Enter your choice: ").strip()
        if choice == '1':
            constituency_name = input("Enter the constituency name: ").strip()
            constituency = constituencies.get(constituency_name)
            if constituency:
                print(constituency)
            else:
                print(f"No constituency named '{constituency_name}' found. Please try again.")
        elif choice == '2':
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice. Please try again.")

# Main Menu Function
def main_menu(mps, constituencies):
    while True:
        print("\nWelcome User! \nHere is the data for the UK July 2024 Elections.\nYou can analyze this data using the options below.")
        print("\nEnter using the numbers beside the following options:")
        print("1. View Your MPs.")
        print("2. Display Constituency Information.")
        print("3. Exit program.")

        try:
            user_choice = int(input("\nEnter your choice: "))
            if user_choice == 1:
                find_mp_submenu(mps)  # Show the "View Your MPs" submenu
            elif user_choice == 2:
                constituency_menu(constituencies)  # Display Constituency Info
            elif user_choice == 3:
                print("Exiting the program. Goodbye!")
                break  # Exit the program
            else:
                print("Invalid choice! Please enter a number between 1, 2, or 3.")
        except ValueError:
            print("Error: Invalid input. Please enter a number.")


# Load MPs from CSV
mps, constituencies = load_mps_from_csv(file)
print("MPs and constituencies loaded successfully.")

# Call the Main Menu
main_menu(mps, constituencies)












    





