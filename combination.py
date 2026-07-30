from spoonacular_api import *
import requests
from dotenv import load_dotenv
import os
import pandas as pd


# flavor_pairings dictionary
flavor_pairings = {
    'sweet': {'Flavor_profile_similar': ['salty', 'umami', 'sweet'], 'Flavor_profile_contrast': ['sour', 'bitter']},
    'sour': {'Flavor_profile_similar': ['bitter', 'sour'], 'Flavor_profile_contrast': ['sweet', 'salty', 'umami']},
    'salty': {'Flavor_profile_similar': ['umami', 'salty'], 'Flavor_profile_contrast': ['sweet', 'sour']},
    'bitter': {'Flavor_profile_similar': ['sour', 'bitter'], 'Flavor_profile_contrast': ['sweet', 'salty']},
    'umami': {'Flavor_profile_similar': ['salty', 'umami'], 'Flavor_profile_contrast': ['sweet', 'sour']}
}


df = pd.read_csv('test4.csv')


df.rename(columns={'Taste (if app)': 'Taste', 'Function (if app)': 'Function'}, inplace=True)


df['Ingredient'] = df['Ingredient'].str.lower().str.strip()
df['Taste'] = df['Taste'].str.lower().str.replace('"', '').str.strip()
df['Pairings'] = df['Pairings'].str.lower().str.replace('"', '').str.strip()

def show_all_pairings_for_ingredient(ingredient: str, df: pd.DataFrame):
    """
    Prints all pairings for a given ingredient from the local CSV.
    If the ingredient isn't found or doesn't have pairings, it prints a notice.
    """
    ingredient = ingredient.lower().strip()
    row = df.loc[df['Ingredient'] == ingredient]
    
    if row.empty:
        print(f"No matching ingredient found for '{ingredient}'.")
        return
    
    pairings_str = row['Pairings'].values[0]
    
    if pd.isna(pairings_str) or not pairings_str.strip():
        print(f"No pairings found for '{ingredient}'.")
    else:
        print(f"Pairings for '{ingredient}':")
        print(pairings_str)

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
            
            # Show Spoonacular results first
            try:
                data = search_recipes_by_ingredients(
                    api_key=API_KEY,
                    ingredients=ingredients_input,
                    number=1
                )
                print_findbyingredients_results(data)
            except requests.exceptions.RequestException as e:
                print(f"An error occurred: {e}")
                continue
            
            # Now also show local pairings (up to the first two ingredients)
            ingredients_list = [ing.strip() for ing in ingredients_input.split(',')]
            print(" pairings ")
            for ingredient in ingredients_list[:2]:
                show_all_pairings_for_ingredient(ingredient, df)

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()