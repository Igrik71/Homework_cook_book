def recipe_file(file_path):
    cook_book = {}

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        dish_name = lines[i].strip()
        if not dish_name:
            i += 1
            continue
        if i + 1 >= len(lines):
            break
        ingredients_count = int(lines[i + 1].strip())

        ingredients = []
        for x in range(ingredients_count):
            if i + 2 + x >= len(lines):
                break
            ingredients_line = lines[i + 2 + x].strip()
            if ingredients_line:
                parts = ingredients_line.split('|')
                if len(parts) == 3:
                    ingredient = {
                    'ingredient_name': parts[0].strip(),
                    'quantity': int(parts[1].strip()),
                    'measure': parts[2].strip()
                    }
                    ingredients.append(ingredient)
        if ingredients:
            cook_book[dish_name] = ingredients
        i += 2 + ingredients_count
        while i < len(lines) and not lines[i].strip():
            i += 1

    return cook_book

cook_book = recipe_file('recipes.txt')
print("Результат для задачи №1:")
for dish, ingredients in cook_book.items():
    print(f"{dish}:")
    for ingredient in ingredients:
        print(f"  {ingredient}")
    print()


def get_shop_list_by_dishes(dishes, person_count, cook_book):
    shop_list = {}
    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                ingredient_name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']
                if ingredient_name in shop_list:
                    shop_list[ingredient_name]['quantity'] += quantity
                else:
                    shop_list[ingredient_name] = {
                        'measure': measure,
                        'quantity': quantity
                    }

    return shop_list

result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2, cook_book)
print("Результат для задачи №2:")
for ingredient, info in result.items():
    print(f"  '{ingredient}': {{'measure': '{info['measure']}', 'quantity': {info['quantity']}}}")

















