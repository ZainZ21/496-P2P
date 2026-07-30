from spoonacular_api import *
import requests
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()
API_KEY = os.environ.get("API_KEY")
BASE_URL = "https://api.spoonacular.com"





def main():

    while True:
        print("\n=== Spoonacular Recipe Search ===")
        print("1) Search recipes by query (complexSearch)")
        print("2) Search recipes by ingredients (findByIngredients)")
        print("3) Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            user_query = input("Enter a recipe name or keyword: ")
            include_ingredients_choice = input("Include specific ingredients? (y/n): ").lower()
            user_query_ingredients = ""
            if include_ingredients_choice == "y":
                user_query_ingredients = input("Enter ingredients (comma-separated): ")

            try:
                data = search_recipes_by_query(
                    api_key=API_KEY,
                    query=user_query,
                    ingredients=user_query_ingredients,
                    number=1
                )
                print_complex_search_result(data)
            except requests.exceptions.RequestException as e:
                print(f"An error occurred: {e}")

        elif choice == "2":
            ingredients_input = input("Enter ingredients (comma-separated): ")
            try:
                data = search_recipes_by_ingredients(
                    api_key=API_KEY,
                    ingredients=ingredients_input,
                    number=1
                )
                print_findbyingredients_results(data)
            except requests.exceptions.RequestException as e:
                print(f"An error occurred: {e}")

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()