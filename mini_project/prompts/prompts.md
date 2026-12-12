# Fitness Log Progress Coach – AI Prompts

## 1. Project Information

**Project Name:** Fitness Log Progress Coach

**AI Provider:** Groq API

**Model:** openai/gpt-oss-20b

**Purpose:** To analyze weekly workout statistics and generate supportive progress feedback and a next-week workout plan.

---

## 2. Prompt 1 – Weekly Progress Feedback

### Original Prompt

```text
You are a supportive workout progress assistant.

Analyze these weekly workout statistics:

[Weekly workout statistics in JSON format]

Provide:
1. Weekly progress summary.
2. Workout consistency information.
3. Positive and motivating feedback.
4. General suggestions for next week.

Rules:
- Use only supplied statistics.
- Do not invent records.
- Do not give medical, injury or supplement advice.
- Use simple and encouraging language.
```

### Improved Prompt

```text
You are a supportive workout progress assistant.

Analyze these weekly workout statistics:

[Weekly workout statistics in JSON format]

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
```

---

## 3. Prompt 2 – Next Week Workout Plan

### Prompt

```text
You are a workout planning assistant.

Create a simple workout plan for next week.

Available exercises:
[Exercise names from the uploaded CSV]

Latest weekly volume:
[Latest weekly volume calculated by Python]

Maximum permitted volume:
[Maximum allowed volume calculated by Python]

Return ONLY valid JSON in this format:

{
    "workout_plan": [
        {
            "day": "Monday",
            "exercise": "Squat",
            "sets": 3,
            "reps": 10
        }
    ]
}

Rules:
- Include 1 to 10 workout entries.
- Use only supplied exercises.
- Use valid day names.
- Sets and reps must be positive whole numbers.
- Do not include explanations outside JSON.
- Do not give medical or injury advice.
```

---

## 4. AI Output Format

The next-week workout plan must follow this JSON structure:

```json
{
    "workout_plan": [
        {
            "day": "Monday",
            "exercise": "Squat",
            "sets": 3,
            "reps": 10
        },
        {
            "day": "Wednesday",
            "exercise": "Bench Press",
            "sets": 3,
            "reps": 8
        }
    ]
}
```

The application validates:
- JSON format.
- Number of workout entries.
- Valid day names.
- Exercise names against the uploaded CSV.
- Positive integer values for sets and reps.

---

## 5. Python-Based Volume Validation

Python calculates workout volume using:

**Volume = Sets × Reps**

The maximum permitted next-week volume is calculated using:

**Maximum Allowed Volume = Latest Weekly Volume × 1.10**

The application accepts the AI-generated plan only when its calculated volume is within the permitted limit.

If the plan exceeds the limit, Python rejects it.

The AI does not decide whether the plan passes the 10% rule.

---

## 6. Prompt Improvement and Retest

### Original Prompt

The original weekly feedback prompt requested:
- Weekly progress summary.
- Workout consistency information.
- Positive and motivating feedback.
- General suggestions for next week.

### Problem Identified

The original prompt could produce general feedback without specifically mentioning actual workout statistics.

### Improvement Made

The prompt was modified to request:
- A weekly progress summary using actual statistics.
- Workout consistency using recorded training days.
- Positive feedback based on actual results.
- One practical suggestion for next week.

Additional rules were introduced:
- Mention actual numbers when available.
- Do not invent improvements or workout records.
- Keep feedback simple and easy to understand.

### Retest Result

**Status: PASS**

After modifying the prompt:
- The application ran successfully.
- Weekly AI feedback was generated.
- Feedback used actual workout statistics.

### Conclusion

The improved prompt encourages more specific, accurate, and understandable weekly workout feedback.

---

## 7. Responsible AI Guidelines

The application follows these rules:

1. Uses only the workout statistics supplied to the AI.
2. Does not invent workout records or improvements.
3. Does not provide medical advice.
4. Does not provide injury treatment advice.
5. Does not provide supplement recommendations.
6. Displays a safety notice to users.
7. Uses Python to calculate statistics and enforce the 10% volume limit.
8. Validates AI-generated JSON before displaying the workout plan.

---

## 8. AI Workflow

1. User uploads a workout CSV file.
2. Pandas validates and processes the dataset.
3. Python calculates weekly statistics.
4. Relevant weekly statistics are sent to Groq for feedback.
5. Groq generates weekly progress feedback.
6. User can request a next-week workout plan.
7. Groq returns the workout plan in JSON format.
8. Python validates the JSON and workout entries.
9. Python calculates the proposed workout volume.
10. The application accepts or rejects the plan using the 10% volume rule.

---

**Project:** Fitness Log Progress Coach  
**Technology:** Python, Streamlit, Pandas, Groq API  
**Model:** openai/gpt-oss-20b