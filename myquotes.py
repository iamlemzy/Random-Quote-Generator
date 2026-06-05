# Random Quote Generator

import requests
import pyperclip

api_key = "9WfF1G3g7p36ZtaEwEbkEUNEZIQPAXPI6f8Nf8QQ"
base_url = "https://api.api-ninjas.com/v2/randomquotes?categories=success,wisdom,inspirational"

# Function to generate quote
def generate_quotes():
    try:
        headers = {"X-Api-Key": api_key}
        response = requests.get(base_url, headers=headers)
        print(response)

        if response.status_code == 200:
            data = response.json()[0]  
          

            return {
                "quote": data["quote"],
                "author": data["author"]
            }
        else:
            print("Error fetching quotes.")
            return None

    except requests.exceptions.RequestException as error:
        print(f"An error occurred: {error}")
        return None


# Display menu
def display_menu():
    print("\nWelcome to Lemzy's Quote Generator")
    print("1. Generate a new random quote")
    print("2. Copy quote to clipboard")
    print("3. Exit")


# Main program
def run_quote_generator():
    current_quote = None

    while True:
        display_menu()
        choice = input("Enter option 1, 2, or 3: ")

        if choice == "1":
            current_quote = generate_quotes()

            if current_quote:
                print(f'\nQuote: "{current_quote["quote"]}"')
                print(f'Author: {current_quote["author"]}')

        elif choice == "2":
            if current_quote:
                quote_text = (
                    f'{current_quote["quote"]} - '
                    f'{current_quote["author"]}'
                )
                pyperclip.copy(quote_text)
                print("Quote copied to clipboard.")
            else:
                print("Generate a quote first.")

        elif choice == "3":
            print("Thanks for using Lemzy's Quote Generator!")
            break

        else:
            print("Please enter a valid option.")


run_quote_generator()