import pandas as pd

foods = pd.read_csv("foods.csv")
materials = pd.read_csv("materials.csv")


def needs(food, shelf_life=30, storage="ambient"):
    n = {"oxygen": 1, "moisture": 1, "light": 1, "breathable": False}
    if food["fat"] == "high":
        n["oxygen"] = 3
        n["light"] = 3
    elif food["fat"] == "medium":
        n["oxygen"] = 2
        n["light"] = 2
    if food["moisture"] == "low":
        n["moisture"] = 3
    if food["respiration"] in ("medium", "high"):
        n["breathable"] = True
    if food["category"] in ("Meat", "Fish"):
        n["oxygen"] = 3
        n["moisture"] = 2
    if shelf_life > 90:
        n["oxygen"] = min(3, n["oxygen"] + 1)
        n["moisture"] = min(3, n["moisture"] + 1)
    if storage == "frozen":
        n["moisture"] = 3
    return n


def recommend(food_name, shelf_life=30, storage="ambient"):
    food = foods[foods["name"] == food_name].iloc[0]
    n = needs(food, shelf_life, storage)
    ok = materials[
        (materials["oxygen_barrier"] >= n["oxygen"])
        & (materials["moisture_barrier"] >= n["moisture"])
        & (materials["light_barrier"] >= n["light"])
    ]
    if n["breathable"]:
        ok = ok[ok["breathable"] == "yes"]
    else:
        ok = ok[ok["breathable"] == "no"]
    ok = ok.sort_values(by=["cost", "recyclable"], ascending=[True, False])
    return ok.head(3)


if __name__ == "__main__":
    for name in foods["name"]:
        print("\n", name)
        print(recommend(name)["name"].to_string(index=False))