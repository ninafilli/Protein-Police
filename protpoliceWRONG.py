import streamlit as st

from food_list import foods
from food_list import notes as food_notes

st.title('🚔 Protein Police 🚔')
st.write('👀 Protein Police is watching you!')
st.write('🧚🏼‍♀️She helps you stay on track with your protein intake!')

#sidebar navigation
page = st.sidebar.radio(
    "Protein Police Navigator",
    [
        "Home",
        "Daily Protein Need Calculator",
        "Meal Protein Tracker",
    ]
)

#Home page
if page == "Home":

    st.title('selct a tool from the sidebar')


# Daily Protein Need Calculator
elif page == "Daily Protein Need Calculator":

    st.header("💪 Calculate Your Daily Protein Needs")

#sex
    sex = st.selectbox(
        "🧑 Sex",
        ["Female", "Male"]
    )

#weight
    weight = st.number_input(
        "⚖️ Weight (kg)"
    )

#activity level but represented by cat images
    st.subheader("Activity Level: choose the cat you identify with")

    if "activity_level" not in st.session_state:
        st.session_state.activity_level = None

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.image("sedentary_cat.png", use_container_width=True)
        st.caption("Sedentary")
        if st.button("potato cat", key="sedentary"):
            st.session_state.activity_level = "Sedentary"

    with col2:
        st.image("little_active_cat.png", use_container_width=True)
        st.caption("Lightly Active")
        if st.button("vibing cat", key="light"):
            st.session_state.activity_level = "Lightly Active"

    with col3:
        st.image("moderately_active_cat.png", use_container_width=True)
        st.caption("Moderately Active")
        if st.button("sprint cat", key="moderate"):
            st.session_state.activity_level = "Moderately Active"

    with col4:
        st.image("weights_lifting_cat.png", use_container_width=True)
        st.caption("Very Active")
        if st.button("Gym Bro Cat", key="active"):
            st.session_state.activity_level = "Very Active"

    activity_level = st.session_state.activity_level

    if activity_level:
        st.success(f"✅ Selected activity level: {activity_level}")

    protein_factors = {
        "Sedentary": 0.8,
        "Lightly Active": 1.3,
        "Moderately Active": 1.5,
        "Very Active": 2.1
    }

    if activity_level:

        protein_goal = (
            weight *
            protein_factors[activity_level]
        )

#display protein intake goal and police verdict
        st.markdown("---")

        st.success(
            f"Recommended protein intake: "
            f"{protein_goal:.0f} g/day"
        )

        if protein_goal < 50:
            st.error("🚨 Protein Police verdict: Criminal Protein Deficiency"
    )

        elif protein_goal < 70:
            st.warning("🥔 Protein Police verdict: Potato detected")

        elif protein_goal < 100:
            st.info("🐱 Protein Police verdict: Pilates girl patent approved")

        elif protein_goal < 130:
            st.success("💪 Protein Police verdict: Respectable Protein Citizen")

        elif protein_goal < 170:
            st.balloons()
            st.success("🏋️ Protein Police verdict: Certified Gym Beast")

        else:
            st.balloons()
            st.success("🦍 Protein Police verdict: Gorilla Mode Activated")


#meal protein tracker
elif page == "Meal Protein Tracker":
    st.header("Is Your Meal Protein Legal?🤨")

    st.write(
        "Declare all protein-containing substances before entering Protein Police territory."
    )


    # Meal memory
    if "meal" not in st.session_state:
        st.session_state.meal = []

    # Food selection
    food_name = st.selectbox(
    "🍽️ Food",
    [""] + sorted(list(foods.keys()))
)

    if food_name in food_notes:

        st.info(
        food_notes[food_name])


    amount = st.number_input(
        "⚖️ Amount (g)",)

    # Add food to meal
    if st.button("➕ Add Food"):

        st.session_state.meal.append(
            {
                "food": food_name,
                "amount": amount
            }
        )

    st.markdown("---")

    st.subheader("🍽️ Current Meal")

    if len(st.session_state.meal) == 0:

        st.info(
            "No food added yet."
        )

    else:

        for item in st.session_state.meal:

            st.write(
                f"✅ {item['amount']} g of {item['food']}"
            )

    # Clear meal button
    if st.button("🗑️ Clear Meal"):

        st.session_state.meal = []

    st.markdown("---")

    if st.button("🚔 Inspect Meal"):

        total_protein = 0
        total_calories = 0

        for item in st.session_state.meal:

            food = item["food"]
            amount = item["amount"]

            protein = (
                foods[food]["protein"]
                * amount / 100
            )

            calories = (
                foods[food]["calories"]
                * amount / 100
            )

            total_protein += protein
            total_calories += calories

        st.metric(
            "💪 Total Protein",
            f"{total_protein:.1f} g"
        )

        st.metric(
            "🔥 Total Calories",
            f"{total_calories:.0f} kcal"
        )

        st.progress(
            min(total_protein / 120, 1.0)
        )

#police inspection verdict
        if total_protein < 10:

            st.error(
                "🚨 Protein Police Verdict: Illegal Meal"
            )

        elif total_protein < 20:

            st.warning(
                "⚠️ Protein Police Verdict: Protein Misdemeanor"
            )

        elif total_protein < 30:

            st.info(
                "😐 Protein Police Verdict: Acceptable Civilian Meal"
            )

        elif total_protein < 50:

            st.success(
                "💪 Protein Police Verdict: Law-Abiding Protein Citizen"
            )

        else:

            st.balloons()

            st.success(
                "🦍 Protein Police Verdict: Excessive Gainz Detected"
            )