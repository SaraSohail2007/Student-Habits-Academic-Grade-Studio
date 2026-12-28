# Student Habits & Academic Grade Prediction (Scikit-learn ML Pipeline)

An end-to-end Machine Learning classification project predicting student academic standing (`High`, `Medium`, `Low` tiers mapped from `A`–`F` grades) from daily study habits and background features, paired with an interactive Streamlit web application.

## Project Structure
- `ML_Pipeline.ipynb` — Exploratory Data Analysis (EDA), preprocessing (`ColumnTransformer`), `LogisticRegression` vs. `RandomForestClassifier` comparison, 5-fold `GridSearchCV` (`f1_macro`), classification report, confusion matrix, feature importance, and artifact export.
- `app.py` — Interactive Streamlit dashboard loading `grade_pipeline.joblib`, `model_metrics.json`, and `student_data.csv`.
- `style.py` — Custom dashboard theme used by `app.py`.
- `student_data.csv` — Student Performance Analytics Dataset (10,000 rows, 14 columns).
- `grade_pipeline.joblib` — Serialized Scikit-learn preprocessing + classifier pipeline.
- `model_metrics.json` — Exported evaluation metrics loaded dynamically by `app.py`.
- `requirements.txt` — Python dependencies.

## Dataset Source, Licence & Leakage Prevention
- **Dataset Source:** Student Performance Analytics Dataset (Kaggle: `upcoderr/student-performance-analytics-dataset`, 10,000 rows, 14 columns). Check the dataset's Kaggle page for exact licence terms and provenance before any external or commercial use.
- **Target Mapping:** Original `grade` (`A`–`F`) is grouped into three tiers: **High** (`A`, `B`), **Medium** (`C`), and **Low** (`D`, `F`).
- **Features Used (8):** `gender`, `study_hours_per_day`, `attendance_percentage`, `participation_score`, `internet_access`, `extra_classes`, `parent_education`, `sleep_hours`.
- **Excluded Columns:** `student_id`, `assignment_score`, `midterm_score`, `final_exam_score`, and `overall_score` were removed to prevent target leakage.

## Why Three-Tier Classification Was Selected
- The original five-grade distribution was heavily imbalanced, with very few observations in `A` and `F` while `C` made up roughly half of the dataset.
- Grouping grades into **High** (`A`/`B`), **Medium** (`C`), and **Low** (`D`/`F`) creates a more balanced multi-class target and improves macro-level evaluation compared to predicting five sparse letter grades from non-exam habit features alone.
- Even with three tiers, habit-only features provide moderate predictive signal, and model predictions are probabilistic estimates rather than guaranteed academic outcomes.

## Results & Model Evaluation
- **Model Comparison & Metrics:** `ML_Pipeline.ipynb` compares a `LogisticRegression` baseline against a `RandomForestClassifier` tuned via 5-fold stratified `GridSearchCV` (`scoring="f1_macro"`) and writes test accuracy, balanced accuracy, weighted F1, macro F1, per-class metrics, and best hyperparameters into `model_metrics.json`.
- **Train vs. Test Gap & Limitations:** Training accuracy is higher than held-out test accuracy (overfitting remains a limitation to investigate further with deeper regularization/tuning), and non-exam habit features reflect statistical associations rather than guaranteed causes.
- **Live Web App:** `[Add Streamlit Community Cloud URL after deployment]`

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
...
