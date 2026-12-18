import os

ENTRY = """Midnight Crispy Chickpea and Tuna Patties
Serves 2 in 20 minutes, one pan, no shopping: two tins become dinner.
You need: 240g canned chickpeas, drained and patted dry; 145g canned tuna, drained; 40g breadcrumbs or crushed crackers; 1 egg; 2 spring onions, sliced; 1 tsp smoked paprika; 1/2 tsp garlic powder; 1/2 tsp salt; 1/4 tsp pepper; 2 tbsp oil.
Lemon yogurt: 120g plain yogurt, 1 tbsp lemon juice, 1 tsp mustard, pinch of chilli flakes and salt.
1. Fork-mash chickpeas until half crushed. Fold in tuna, crumbs, egg, onion and spices. Rest 5 minutes.
2. Shape 6 patties, each about 2cm thick, with damp hands.
3. Heat oil in a nonstick pan on medium. Fry 3 to 4 minutes per side, undisturbed, until deep golden, crisp and steaming hot in the centre.
4. Stir the lemon yogurt and spoon over the hot patties.
Pro tip: dry chickpeas are the secret. Wet ones steam and slump; dry ones fry into a proper crust.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
