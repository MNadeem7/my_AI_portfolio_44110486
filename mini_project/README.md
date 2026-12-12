# Fitness Log Progress Coach 💪

## 1. Project Overview

Fitness Log Progress Coach is an AI-powered workout tracking application built using Python, Streamlit, Pandas, and the Groq API.

The application allows users to upload their workout history in CSV format, analyze workout progress, view personal bests, and receive AI-generated weekly feedback and a suggested workout plan for the next week.

## 2. Problem Statement

People who exercise regularly may find it difficult to track their workout progress and understand changes in their training consistency.

This project helps users organize their workout records, calculate weekly statistics, and receive understandable feedback based on their recorded data.

## 3. Project Objectives

- Upload and validate workout records using CSV.
- Calculate weekly workout volume using Pandas.
- Track workout consistency.
- Identify personal bests.
- Display exercise progress charts.
- Generate weekly feedback using the Groq API.
- Generate a next-week workout plan.
- Enforce a maximum 10% increase in workout volume using Python.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Pandas | Data processing and calculations |
| Groq API | AI-generated feedback and workout plans |
| CSV | Workout dataset |
| JSON | Structured AI workout plan output |

**AI Model:** `openai/gpt-oss-20b`

## 5. Dataset Information

The project uses a synthetic workout dataset containing 100 records.

**Dataset file:** `data/workout_log.csv`

### Required Columns

| Column | Description |
|---|---|
| date | Workout date |
| exercise | Exercise name |
| sets | Number of sets |
| reps | Repetitions |
| weight_kg | Recorded weight in kilograms |
| duration_min | Workout duration in minutes |
| effort | Workout effort rating |

The dataset contains no real personal workout information.

## 6. Application Features

### CSV Upload and Validation
- Upload workout records in CSV format.
- Check required columns.
- Display uploaded records.
- Handle empty files and invalid records.

### Workout Statistics
- Calculate weekly workout volume.
- Calculate training days.
- Display workout summaries.
- Track personal best recorded weights.

### Progress Visualization
- Display exercise progress using charts.
- Show weekly workout statistics.

### AI Weekly Feedback
- Generate weekly progress summaries.
- Provide workout consistency information.
- Give positive feedback based on recorded statistics.
- Suggest one practical improvement for the next week.

### Next-Week Workout Plan
- Generate a workout plan using Groq AI.
- Receive structured JSON output.
- Validate exercise names, days, sets, and repetitions.
- Check the proposed plan using Python.

### 10% Volume Validation

The application calculates:

`Workout Volume = Sets × Reps`

`Maximum Allowed Volume = Previous Week Volume × 1.10`

Python checks the proposed plan and rejects it if its calculated volume exceeds the permitted limit.

This volume measure is a repetition-volume calculation, not weighted tonnage.

## 7. Project Structure

```text
AI_fitness_log_progress/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
├── .gitignore
│
├── data/
│   └── workout_log.csv
│
├── prompts/
│   └── prompts.md
│
└── .streamlit/
    └── secrets.toml
```

**Note:** `secrets.toml` contains the private Groq API key and must not be uploaded to GitHub.

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd AI_fitness_log_progress
```

### Step 3: Create a Virtual Environment

```bash
py -3.14 -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure the Groq API Key

Create the file:

`.streamlit/secrets.toml`

Add:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

Replace the placeholder with your own API key. Never publish the key.

### Step 7: Run the Application

```bash
streamlit run app.py
```

## 9. AI Workflow

1. User uploads a workout CSV file.
2. Pandas validates and processes the dataset.
3. Python calculates weekly workout statistics.
4. Relevant statistics are sent to the Groq API.
5. Groq generates weekly progress feedback.
6. Groq generates a next-week workout plan when requested.
7. Python validates the AI-generated JSON.
8. Python checks the proposed workout volume.
9. The application displays the accepted plan or a rejection message.

## 10. Prompt Engineering

The project uses two main AI prompts:

1. Weekly Progress Feedback Prompt.
2. Next-Week Workout Plan Prompt.

One prompt improvement was performed on the weekly feedback prompt.

The improved prompt requests actual workout statistics, recorded training days, positive feedback based on actual results, and one practical suggestion.

**Retest result:** The application ran successfully and generated weekly feedback after the prompt change.

The complete prompts and improvement documentation are available in:

`prompts/prompts.md`

## 11. Testing Results

The project includes 12 documented test cases in `test-log.md`.

Testing covers:

- Valid CSV upload.
- Empty CSV handling.
- Missing required columns.
- Invalid dates.
- Missing values.
- Weekly volume calculation.
- Weekly AI feedback.
- Next-week workout plan.
- Standalone 10% threshold calculation.
- Only one recorded week.
- Missing calendar week.
- Invalid JSON handling.

Some checks were verified using standalone Python tests or code inspection rather than a live invalid AI response. Refer to `test-log.md` for the exact testing methods and limitations.

## 12. Responsible AI

The application follows these responsible AI practices:

- Uses only relevant workout statistics.
- Does not invent workout records.
- Does not provide medical advice.
- Does not provide injury treatment advice.
- Does not provide supplement recommendations.
- Uses Python for calculations and volume validation.
- Validates AI-generated JSON before displaying the plan.
- Includes a safety notice.

Users should consult a qualified professional for health or pain-related concerns.

## 13. Future Deployment

**GitHub Repository:** To be added.

**Streamlit Cloud Application:** To be added.

## 14. Conclusion

Fitness Log Progress Coach demonstrates how Python, Streamlit, Pandas, and Generative AI can work together to analyze workout records and provide understandable progress feedback.

The project combines data processing, visualization, AI integration, structured output validation, and responsible AI practices.

---

**Project Name:** Fitness Log Progress Coach

**AI Provider:** Groq

**AI Model:** openai/gpt-oss-20b