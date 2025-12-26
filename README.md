# Student Performance & Risk Prediction System

This project is about predicting whether a student is academically at risk using machine learning.
The main idea is to identify students who may struggle **before final results**, so that timely academic support can be provided.

I worked on this project to understand how real student data can be used to make meaningful predictions, rather than just focusing on model accuracy.


## About the Project

In many educational systems, students are identified as weak only after they fail.
This project tries to solve that problem by predicting academic risk early, based on internal exam scores and study-related behaviour.

The project was built step by step, starting from data analysis and feature selection, and finally deploying the model using a simple interface.


## Dataset

This project uses the **UCI Student Performance Dataset (student-mat.csv)**.
The dataset contains academic performance, attendance, and study behaviour information of students.


## Feature Selection and Reasoning

The original dataset contains many features.
However, using all of them is not always practical, especially for deployment.

For this project, I selected the following five features:

- **G1** – First internal exam score  
- **G2** – Second internal exam score  
- **absences** – Number of school absences  
- **studytime** – Weekly study time  
- **failures** – Number of past academic failures  

These features were chosen because:

- G1 and G2 directly represent a student’s academic progress.
- Failures indicate past academic difficulty.
- Study time and absences reflect learning effort and engagement.
- During model training, these features showed strong contribution based on Random Forest feature importance.
- All selected features are easy to obtain in real academic settings, which makes the model more realistic and usable.

This helped keep the model simple, interpretable, and suitable for deployment.


## Target Variable

A new target variable called `risk` was created using the final grade (G3):

- **risk = 1** → Student is at risk (G3 < 10)  
- **risk = 0** → Student is not at risk (G3 ≥ 10)  

This converts the problem into a binary classification task focused on early risk detection.


## Model Used

A **Random Forest Classifier** was used for this project because it performs well with non-linear data and provides feature importance.
Since the dataset is slightly imbalanced, `class_weight = "balanced"` was used during training.


## Model Evaluation

Because this is a risk prediction problem, accuracy alone is not enough.
Missing an at-risk student is more serious than a false warning.

So, the model was evaluated using:
- **Recall for the at-risk class**
- **F1-score**
- **Confusion matrix**

Although the model achieved strong overall performance, accuracy was not treated as the primary evaluation metric due to class imbalance in the dataset.


## Deployment

To demonstrate the model, a simple **Streamlit web interface** was created.
Users can enter student details and instantly see whether the student is predicted to be at risk.

The same features used during training are used in the interface to avoid feature mismatch issues.


## Learning Outcomes

From this project, I learned:
- How to select meaningful features from real datasets
- How to evaluate models beyond just accuracy
- How to handle class imbalance in classification problems
- How to connect a trained ML model to a simple user interface
- How to build an end-to-end machine learning project


## Future Improvements

- Add more behavioural or time-based features
- Experiment with other models like Gradient Boosting
- Deploy the application online
- Improve result explanations for users



