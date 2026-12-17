import streamlit as st
from recommend import foods, needs, recommend

st.title("Food Packaging Recommender")

food_name = st.selectbox("Food item", foods["name"])
storage = st.selectbox("Storage type", ["ambient", "chilled", "frozen"])
shelf_life = st.number_input("Shelf life needed (days)", min_value=1, max_value=730, value=30)

if st.button("Recommend"):
    food = foods[foods["name"] == food_name].iloc[0]
    n = needs(food, shelf_life, storage)
    st.write("Barrier needed (1 = low, 3 = high):")
    st.write("Oxygen:", n["oxygen"], "| Moisture:", n["moisture"], "| Light:", n["light"])
    if n["breathable"]:
        st.write("Breathable film needed (fresh produce)")

    result = recommend(food_name, shelf_life, storage)
    if result.empty:
        st.warning("No suitable material found in the database.")
    else:
        st.subheader("Top recommendations")
        st.table(result[["name", "cost", "recyclable"]].reset_index(drop=True))