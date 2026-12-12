# Fitness Log Progress Coach – Test Log

## Testing Results

| No. | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Valid CSV upload | CSV uploads successfully | 100 records uploaded and displayed | PASS |
| 2 | Empty CSV | Display empty-file error | Empty-file error displayed | PASS |
| 3 | Missing columns | Identify missing columns | Missing required columns identified | PASS |
| 4 | Invalid dates | Skip invalid-date records | Invalid record skipped; valid record accepted | PASS |
| 5 | Missing values | Skip incomplete records | Record with missing value skipped | PASS |
| 6 | Weekly volume calculation | Calculate sets × reps correctly | Total volume calculated as 86 | PASS |
| 7 | Weekly AI feedback | Generate progress summary | AI feedback displayed successfully | PASS |
| 8 | Next-week plan | Generate a valid workout plan | Workout plan displayed successfully | PASS |
| 9 | 10% volume threshold | Reject plans exceeding the allowed volume | Standalone threshold test returned REJECTED for 1200 against a maximum of 1100 | PASS |
| 10 | Only one recorded week | Display comparison warning | Warning displayed correctly | PASS |
| 11 | Missing calendar week | Prevent invalid week-to-week comparison | Missing-week warning displayed correctly | PASS |
| 12 | Invalid AI JSON handling | Display an error for invalid JSON | Standalone Python test detected invalid JSON; app error handler verified by code inspection | PASS |

## Test Summary

- Total test cases: 12
- Passed: 12
- Failed: 0
- Pending: 0

## Notes

- Dataset contains 100 synthetic workout records.
- All seven required CSV columns were verified.
- Weekly volume is calculated using sets × reps.
- The 10% threshold was verified using a standalone Python calculation. The full in-app oversized-plan rejection branch has not yet been independently tested.
- Invalid dates and missing values are handled by skipping invalid records.
- The application displays warnings when weekly comparison is not possible.
- Invalid JSON handling was tested using standalone Python and verified by inspecting the application's error handler. An actual invalid Groq response has not been tested inside Streamlit.