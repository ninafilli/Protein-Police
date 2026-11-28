import streamlit as st

from food_list import foods
from food_list import notes as food_notes
from food_list import iron_rich_foods
from food_list import iron_enhancers
from food_list import strong_iron_inhibitors
from food_list import moderate_iron_inhibitors


st.title('🚔 Protein Police 🚔')
st.write('👀 Protein Police is watching you!')
st.write('🧚🏼‍♀️She helps you stay on track with your protein intake')
st.write('(only animal and environmentally friendly protein sources allowed🌱🦋)')

#sidebar navigation
page = st.sidebar.radio(
    "Protein Police Navigator",
    [
        "Home",
        "Daily Protein Need Calculator",
        "Meal Protein Tracker",
        "🩸 Iron Police Inspector"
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

    st.write("Declare all protein-containing substances before entering Protein Police territory.")
    st.write("remember: police do not tolerate dead animals 🙅🏻‍♀️🥩")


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
        protein_density = (total_protein / total_calories * 100)

        st.metric("⚖️ Protein Density",
            f"{protein_density:.1f} g / 100 kcal")

        if protein_density < 2:

            st.error(
                "🚨 Protein Police Verdict: Protein Crime Scene"
        )

        elif protein_density < 4:

            st.warning(
                "🍩 Protein Police Verdict: Mostly Empty Calories"
            )

        elif protein_density < 6:

            st.info(
                "😐 Protein Police Verdict: Acceptable Civilian Meal"
            )

        elif protein_density < 8:

            st.success(
                "💪 Protein Police Verdict: High-Protein Citizen"
            )

        elif protein_density < 12:

            st.balloons()

            st.success(
                "🏋️ Protein Police Verdict: Elite Protein Operative"
            )

        else:

            st.balloons()

            st.success(
                "🦍 Protein Police Verdict: Gorilla Mode Meal"
            )

# Iron Police Inspector
elif page == "🩸 Iron Police Inspector":
    st.header("🩸 Iron Police Inspector")

    st.write(
        "Find out how much iron your meal provides, how much is likely to be absorbed, and how to improve it."
    )

    # --------------------------------------------------
    # DAILY REQUIREMENT
    # --------------------------------------------------

    sex = st.selectbox(
        "🧑 Select sex",
        ["Female", "Male"]
    )

    if sex == "Female":
        iron_requirement = 18
    else:
        iron_requirement = 8

    st.metric(
        "🩸 Recommended Iron Intake",
        f"{iron_requirement} mg/day"
    )

    st.markdown("---")

    # --------------------------------------------------
    # CREATE MEAL MEMORY
    # --------------------------------------------------

    if "iron_meal" not in st.session_state:
        st.session_state.iron_meal = []

    st.subheader("🍽️ Add Food To Your Meal")

    food_name = st.selectbox(
        "Food",
        [""] + sorted(list(foods.keys())),
        key="iron_food_selector"
    )

    # show portion note if available
    if food_name in food_notes:

        st.info(
            food_notes[food_name]
        )

    # amount input
    amount = st.number_input(
        "⚖️ Amount (g)",
        min_value=0,
        value=100,
        key="iron_amount"
    )

    # add food button
    if st.button("➕ Add Food", key="iron_add_food"):

        if food_name != "":

            st.session_state.iron_meal.append(
                {
                    "food": food_name,
                    "amount": amount
                }
            )

    st.markdown("---")

    # --------------------------------------------------
    # SHOW CURRENT MEAL
    # --------------------------------------------------

    st.subheader("📋 Current Meal")

    if len(st.session_state.iron_meal) == 0:

        st.info(
            "No foods added yet."
        )

    else:

        for item in st.session_state.iron_meal:

            st.write(
                f"✅ {item['amount']} g of {item['food']}"
            )

    if st.button("🗑️ Clear Meal", key="clear_iron_meal"):

        st.session_state.iron_meal = []

        st.rerun()

    st.markdown("---")

    # --------------------------------------------------
    # INSPECTION BUTTON
    # --------------------------------------------------

    if st.button("🚔 Inspect Iron Absorption"):

        if len(st.session_state.iron_meal) == 0:

            st.warning(
                "🚨 No meal declared for inspection."
            )

        else:

            # ------------------------------------------
            # CALCULATE IRON
            # ------------------------------------------

            total_iron = 0

            enhancers_found = []
            inhibitors_found = []
            beta_found = []

            beta_carotene_foods = [
                "carrots",
                "sweet potatoes",
                "pumpkin",
                "mango",
                "papaya"
            ]

            for item in st.session_state.iron_meal:

                food = item["food"]
                amount = item["amount"]

                # Iron contribution

                if food in iron_rich_foods:

                    total_iron += (
                        iron_rich_foods[food]
                        * amount
                        / 100
                    )

                # Enhancers

                if food in iron_enhancers:
                    enhancers_found.append(food)

                # Inhibitors

                if food in strong_iron_inhibitors:
                    inhibitors_found.append(food)

                if food in moderate_iron_inhibitors:
                    inhibitors_found.append(food)

                # Beta carotene foods

                if food in beta_carotene_foods:
                    beta_found.append(food)

            # ------------------------------------------
            # ESTIMATED ABSORPTION
            # ------------------------------------------

            absorption = 0.10

            # Vitamin C effect

            if len(enhancers_found) > 0:

                absorption *= 1.8

            # Beta carotene effect

            if len(beta_found) > 0:

                absorption *= 1.2

            # Dairy/calcium inhibitors

            for food in inhibitors_found:

                if food in moderate_iron_inhibitors:

                    absorption *= 0.8

            # Tea/coffee/polyphenol inhibitors

            for food in inhibitors_found:

                if food in strong_iron_inhibitors:

                    absorption *= 0.5

            # Prevent crazy values

            absorption = min(absorption, 0.30)
            absorption = max(absorption, 0.01)

            bioavailable_iron = (
                total_iron
                * absorption
            )

            # ------------------------------------------
            # RESULTS
            # ------------------------------------------

            st.subheader("🩸 Iron Investigation Results")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "🩸 Total Iron",
                    f"{total_iron:.1f} mg"
                )

            with col2:

                st.metric(
                    "📈 Absorption",
                    f"{absorption*100:.0f}%"
                )

            with col3:

                st.metric(
                    "🧬 Bioavailable Iron",
                    f"{bioavailable_iron:.1f} mg"
                )

            st.markdown("---")

            # ------------------------------------------
            # EXPLAIN WHY
            # ------------------------------------------

            st.subheader("🔍 Why Did We Reach This Verdict?")

            if len(enhancers_found) > 0:

                st.success(
                    "✅ Vitamin C enhancers detected: "
                    + ", ".join(enhancers_found)
                )

            else:

                st.warning(
                    "⚠️ No vitamin C enhancers detected."
                )

            if len(beta_found) > 0:

                st.success(
                    "🥕 Beta-carotene enhancers detected: "
                    + ", ".join(beta_found)
                )

            if len(inhibitors_found) > 0:

                st.error(
                    "🚨 Absorption inhibitors detected: "
                    + ", ".join(inhibitors_found)
                )

            else:

                st.success(
                    "✅ No major absorption inhibitors detected."
                )

            st.markdown("---")

            # ------------------------------------------
            # IMPROVEMENT SUGGESTIONS
            # ------------------------------------------

            st.subheader("💡 How Could You Improve This Meal?")

            if len(enhancers_found) == 0:

                st.write(
                    "🍊 Add vitamin C sources such as oranges, kiwi, strawberries or bell peppers."
                )

            if len(beta_found) == 0:

                st.write(
                    "🥕 Add carrots, pumpkin or sweet potatoes."
                )

            if len(inhibitors_found) > 0:

                st.write(
                    "☕ Consider consuming coffee, tea, dark chocolate or dairy products away from the meal."
                )

            if total_iron < 3:

                st.write(
                    "🫘 Consider adding lentils, beans, tofu, quinoa or pumpkin seeds."
                )

            st.markdown("---")

            # ------------------------------------------
            # FINAL POLICE VERDICT
            # ------------------------------------------

            if bioavailable_iron < 0.5:

                st.error(
                    "🚨 Iron Police Verdict: Iron Crime Scene Detected"
                )

            elif bioavailable_iron < 1.0:

                st.warning(
                    "⚠️ Iron Police Verdict: Suspiciously Low Iron Absorption"
                )

            elif bioavailable_iron < 2.0:

                st.info(
                    "😐 Iron Police Verdict: Acceptable Civilian Meal"
                )

            elif bioavailable_iron < 3.0:

                st.success(
                    "✅ Iron Police Verdict: Law-Abiding Iron Citizen"
                )

            else:

                st.balloons()

                st.success(
                    "🩸🏆 Iron Police Verdict: Elite Iron Absorption Meal"
                )

    #explanation button
    with st.expander("🔬 Biological Explanation"):

        st.markdown(
        """
            ### 🩸 What is non-heme iron?

            Most iron in plant foods is non-heme iron, and compared to heme iron (from animal sources), it is absorbed less efficiently.
            Its absorption can vary between **2% and 20%** depending on the meal.

            ---

            ### 🍊 Vitamin C

            Vitamin C converts iron into a more absorbable form.

            Examples:
            - Bell peppers
            - Kiwi
            - Oranges
            - Strawberries

            ---

            ### 🥕 Beta-carotene

            Beta-carotene may enhance iron uptake.

            Examples:
            - Carrots
            - Pumpkin
            - Sweet potatoes
            - Mango

            ---

            ### ☕️ Iron inhibitors

            These compounds can reduce iron absorption:

            - Coffee
            - Tea
            - Cocoa
            - Dark chocolate
            - Dairy products (calcium)

            ---

            ### 🚔 What is Iron Police doing?

            Iron Police does **not only calculate iron content**.

            It also estimates how favourable the meal environment is for iron absorption.
            """
                )