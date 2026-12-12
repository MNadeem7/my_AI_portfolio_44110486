
import streamlit as st
import pandas as pd
from groq import Groq
import json
import re


# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Fitness Log Progress Coach",
    page_icon="💪",
    layout="wide"
)

MODEL_NAME = "openai/gpt-oss-20b"


def get_groq_client():
    try:
        api_key = st.secrets["GROQ_API_KEY"]
        return Groq(api_key=api_key)

    except Exception:
        st.error(
            "Groq API key not found. "
            "Please configure GROQ_API_KEY in "
            ".streamlit/secrets.toml."
        )
        return None


# ==========================================
# 2. APPLICATION TITLE
# ==========================================

st.title("💪 Fitness Log Progress Coach")

st.write(
    "Track your workout progress and receive "
    "AI-powered weekly fitness feedback."
)

st.info(
    "Safety Notice: This application provides general "
    "workout progress feedback only. It does not provide "
    "medical, injury, or supplement advice. If you experience "
    "pain or have health concerns, consult a qualified "
    "healthcare professional."
)


# ==========================================
# 3. CSV UPLOAD
# ==========================================

st.header("Upload Your Workout Log")

uploaded_file = st.file_uploader(
    "Upload your workout_log.csv file",
    type=["csv"]
)

required_columns = [
    "date",
    "exercise",
    "sets",
    "reps",
    "weight_kg",
    "duration_min",
    "effort"
]

if uploaded_file is None:
    st.info("Please upload your workout CSV file to continue.")
    st.stop()


# ==========================================
# 4. READ CSV
# ==========================================

try:
    df = pd.read_csv(uploaded_file)

    if df.empty:
        st.error("The uploaded CSV file is empty.")
        st.stop()

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            f"Missing required columns: {missing_columns}"
        )
        st.stop()

except pd.errors.EmptyDataError:
    st.error("The uploaded CSV file is empty.")
    st.stop()

except Exception as e:
    st.error(f"Unable to process CSV file: {e}")
    st.stop()


# ==========================================
# 5. DATA CLEANING
# ==========================================

df = df[required_columns].copy()

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

numeric_columns = [
    "sets",
    "reps",
    "weight_kg",
    "duration_min",
    "effort"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df["exercise"] = (
    df["exercise"]
    .astype("string")
    .str.strip()
)

df = df.dropna(
    subset=required_columns
)

df = df[
    (df["exercise"] != "") &
    (df["sets"] >= 0) &
    (df["reps"] >= 0) &
    (df["weight_kg"] >= 0) &
    (df["duration_min"] >= 0) &
    (df["effort"].between(1, 10))
].copy()

if df.empty:
    st.error(
        "No valid workout records were found."
    )
    st.stop()

if not all(
    (df[column] % 1 == 0).all()
    for column in ["sets", "reps"]
):
    st.error(
        "Sets and reps must contain whole numbers."
    )
    st.stop()

df["sets"] = df["sets"].astype(int)
df["reps"] = df["reps"].astype(int)

df = df.sort_values(
    "date"
).reset_index(drop=True)

# Volume calculation
df["volume"] = (
    df["sets"] * df["reps"]
)

# Monday is the beginning of each calendar week.
df["week_start"] = (
    df["date"]
    - pd.to_timedelta(
        df["date"].dt.weekday,
        unit="D"
    )
)


# ==========================================
# 6. DISPLAY WORKOUT DATA
# ==========================================

st.header("Workout Log Preview")

st.dataframe(
    df[required_columns],
    use_container_width=True
)

st.success(
    f"Successfully loaded {len(df)} valid workout records."
)


# ==========================================
# 7. WEEKLY STATISTICS
# ==========================================

st.header("Weekly Progress")

weekly_stats = (
    df.groupby("week_start")
    .agg(
        total_volume=("volume", "sum"),
        training_days=("date", "nunique"),
        total_workouts=("exercise", "count")
    )
    .reset_index()
    .sort_values("week_start")
)

st.subheader("Weekly Statistics")

st.dataframe(
    weekly_stats,
    use_container_width=True
)

latest_week = weekly_stats.iloc[-1]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Records",
    len(df)
)

col2.metric(
    "Latest Week Volume",
    int(latest_week["total_volume"])
)

col3.metric(
    "Training Days",
    int(latest_week["training_days"])
)


# ==========================================
# 8. EXERCISE PROGRESS CHART
# ==========================================

st.header("Exercise Progress Chart")

exercise_progress = (
    df.groupby("exercise")["volume"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(exercise_progress)


# ==========================================
# 9. PERSONAL BESTS
# ==========================================

st.header("Personal Bests")

strength_data = df[
    (df["weight_kg"] > 0) &
    (df["sets"] > 0) &
    (df["reps"] > 0)
]

if not strength_data.empty:

    personal_bests = (
        strength_data
        .groupby("exercise")["weight_kg"]
        .max()
        .reset_index()
        .rename(
            columns={
                "weight_kg":
                "Highest Recorded Weight (kg)"
            }
        )
    )

    st.dataframe(
        personal_bests,
        use_container_width=True
    )

    st.caption(
        "Personal bests represent the highest recorded "
        "weight for each exercise, not verified one-rep maximums."
    )

else:
    st.info(
        "No strength exercise records are available."
    )


# ==========================================
# 10. AI WEEKLY FEEDBACK
# ==========================================

st.header("AI Weekly Progress Feedback")

if st.button("Generate Weekly Feedback"):

    client = get_groq_client()

    if client is not None:

        try:

            weekly_summary = weekly_stats.to_dict(
                orient="records"
            )

            prompt = f"""
            You are a supportive workout progress assistant.

            Analyze these weekly workout statistics:

            {json.dumps(weekly_summary, default=str)}

            Provide:
            1. A weekly progress summary using actual statistics.
            2. Workout consistency information using recorded training days.
            3. Positive and motivating feedback based on actual results.
            4. One practical suggestion for next week.

            Rules:
            - Mention actual numbers when available.
            - Do not invent improvements or workout records.
            - Keep the feedback simple and easy to understand.
            - Use only supplied statistics.
            - Do not give medical, injury or supplement advice.
            """

            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3
            )

            feedback = (
                response.choices[0].message.content
            )

            if feedback:

                st.subheader("Your Weekly Feedback")
                st.write(feedback)

            else:

                st.warning(
                    "The AI returned empty feedback."
                )

        except Exception as e:

            st.error(f"Groq API error: {e}")


# ==========================================
# 11. NEXT WEEK WORKOUT PLAN
# ==========================================

st.header("Next Week Workout Plan")

if st.button("Generate Next Week Plan"):

    # Check for at least two recorded weeks.
    if len(weekly_stats) < 2:

        st.warning(
            "At least two recorded weeks are required "
            "to compare workout volume."
        )

    # Check whether the two latest recorded weeks
    # are consecutive calendar weeks.
    elif (
        weekly_stats.iloc[-1]["week_start"]
        - weekly_stats.iloc[-2]["week_start"]
    ).days != 7:

        st.warning(
            "A calendar week is missing from your workout "
            "history. Please upload consecutive weekly "
            "workout records before generating the next-week plan."
        )

    else:

        client = get_groq_client()

        if client is not None:

            try:

                last_week_volume = float(
                    weekly_stats.iloc[-1]["total_volume"]
                )

                maximum_allowed_volume = (
                    last_week_volume * 1.10
                )

                exercise_list = (
                    df["exercise"]
                    .dropna()
                    .unique()
                    .tolist()
                )

                prompt = f"""
                You are a workout planning assistant.

                Create a simple workout plan for next week.

                Available exercises:
                {json.dumps(exercise_list)}

                Latest weekly volume:
                {last_week_volume}

                Maximum permitted volume:
                {maximum_allowed_volume}

                Return ONLY valid JSON in this format:

                {{
                    "workout_plan": [
                        {{
                            "day": "Monday",
                            "exercise": "Squat",
                            "sets": 3,
                            "reps": 10
                        }}
                    ]
                }}

                Rules:
                - Include 1 to 10 workout entries.
                - Use only supplied exercises.
                - Use valid day names.
                - Sets and reps must be positive whole numbers.
                - Do not include explanations outside JSON.
                - Do not give medical or injury advice.
                """

                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.2
                )

                ai_response = (
                    response.choices[0].message.content
                )

                if not ai_response:

                    st.error(
                        "The AI returned an empty workout plan."
                    )
                    st.stop()

                cleaned_response = re.sub(
                    r"^```(?:json)?\s*|\s*```$",
                    "",
                    ai_response.strip(),
                    flags=re.IGNORECASE
                )

                plan_data = json.loads(
                    cleaned_response
                )

                if (
                    not isinstance(plan_data, dict) or
                    not isinstance(
                        plan_data.get("workout_plan"),
                        list
                    )
                ):

                    st.error(
                        "Invalid AI workout plan format."
                    )
                    st.stop()

                workout_plan = (
                    plan_data["workout_plan"]
                )

                if not 1 <= len(workout_plan) <= 10:

                    st.error(
                        "The plan must contain between "
                        "1 and 10 workout entries."
                    )
                    st.stop()

                valid_days = [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday",
                    "Sunday"
                ]

                validated_plan = []

                for item in workout_plan:

                    if not isinstance(item, dict):

                        raise ValueError(
                            "Invalid workout entry."
                        )

                    day = item.get("day")
                    exercise = item.get("exercise")
                    sets = item.get("sets")
                    reps = item.get("reps")

                    if (
                        not isinstance(day, str) or
                        day not in valid_days
                    ):

                        raise ValueError(
                            "Invalid workout day."
                        )

                    if (
                        not isinstance(exercise, str) or
                        exercise not in exercise_list
                    ):

                        raise ValueError(
                            "Unknown exercise in AI plan."
                        )

                    if (
                        type(sets) is not int or sets <= 0 or
                        type(reps) is not int or reps <= 0
                    ):

                        raise ValueError(
                            "Sets and reps must be positive integers."
                        )

                    validated_plan.append({
                        "day": day,
                        "exercise": exercise,
                        "sets": sets,
                        "reps": reps
                    })

                plan_df = pd.DataFrame(
                    validated_plan
                )

                plan_df["volume"] = (
                    plan_df["sets"] *
                    plan_df["reps"]
                )

                ai_plan_volume = float(
                    plan_df["volume"].sum()
                )

                # Display validation results.
                st.subheader("10% Volume Validation")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Latest Week Volume",
                    f"{last_week_volume:.0f}"
                )

                col2.metric(
                    "Maximum Allowed Volume",
                    f"{maximum_allowed_volume:.0f}"
                )

                col3.metric(
                    "AI Plan Volume",
                    f"{ai_plan_volume:.0f}"
                )

                # Enforce the 10% rule in Python.
                if ai_plan_volume <= maximum_allowed_volume:

                    st.success(
                        "Plan accepted! It is within "
                        "the 10% weekly volume limit."
                    )

                    st.subheader(
                        "Your Next Week Workout Plan"
                    )

                    st.dataframe(
                        plan_df.drop(
                            columns=["volume"]
                        ),
                        use_container_width=True
                    )

                else:

                    st.error(
                        "Plan rejected! The AI-generated "
                        "plan exceeds the maximum allowed volume."
                    )

                    st.warning(
                        "Please generate another plan "
                        "with a lower total volume."
                    )

            except json.JSONDecodeError:

                st.error(
                    "The AI returned invalid JSON. "
                    "Please try again."
                )

            except ValueError as e:

                st.error(
                    f"Invalid workout plan: {e}"
                )

            except Exception as e:

                st.error(
                    f"Groq API error: {e}"
                )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "Fitness Log Progress Coach | "
    "Python | Streamlit | Pandas | Groq AI"
)
