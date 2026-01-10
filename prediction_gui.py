import tkinter as tk
from tkinter import messagebox
import pandas as pd
import joblib

# Load the trained model
try:
    model = joblib.load('completion_status_model.pkl')
except FileNotFoundError:
    tk.messagebox.showerror("Error", "Model file not found. Please ensure 'completion_status_model.pkl' exists.")
    exit()

# Mappings from categorical to numerical
mappings = {
    'Department': {
        'Analytics': 0,
        'Finance': 1,
        'HR': 2,
        'Legal': 3,
        'Operations': 4,
        'Procurement': 5,
        'R&D': 6,
        'Sales & Marketing': 7,
        'Technology': 8
    },
    
    'Region': { 
        'region_1': 0,
        'region_10': 1,
        'region_11': 2,
        'region_12': 3,
        'region_13': 4,
        'region_14': 5,
        'region_15': 6,
        'region_16': 7,
        'region_17': 8,
        'region_18': 9,
        'region_19': 10,
        'region_2': 11,
        'region_20': 12,
        'region_21': 13,
        'region_22': 14,
        'region_23': 15,
        'region_24': 16,
        'region_25': 17,
        'region_26': 18,
        'region_27': 19,
        'region_28': 20,
        'region_29': 21,
        'region_3': 22,
        'region_30': 23,
        'region_31': 24,
        'region_32': 25,
        'region_33': 26,
        'region_34': 27,
        'region_4': 28,
        'region_5': 29,
        'region_6': 30,
        'region_7': 31,
        'region_8': 32,
        'region_9': 33
    },

    'Education': {"Master's & above": 3, "Bachelor's": 2, 'Below Secondary': 1},
    'Gender': {'Female': 0, 'Male': 1},


    'Recruitment Channel': {
        'Other': 0,
        'Referred': 1,
        'Sourcing': 2
    },
    'Is Promoted': {
        'Yes': 1,
        'No': 0
    },
     'Awards Won': {
        'Yes': 1,
        'No': 0
    }
}

def predict_completion():
    try:
        # Get dropdown values
        department = mappings['Department'][department_var.get()]
        education = mappings['Education'][education_var.get()]
        region = mappings['Region'][region_var.get()]
        gender = mappings['Gender'][gender_var.get()]
        recruitment_channel = mappings['Recruitment Channel'][recruitment_var.get()]
        is_promoted = mappings['Is Promoted'][is_promoted_var.get()]
        awards_won = mappings['Awards Won'][awards_won_var.get()]

        # Validate and get numeric fields
        no_of_trainings = entry_trainings.get().strip()
        age = entry_age.get().strip()
        previous_year_rating = entry_rating.get().strip()
        length_of_service = entry_service.get().strip()

        # Check if any numeric field is empty
        if any(field == '' for field in [no_of_trainings, age, previous_year_rating, length_of_service]):
            raise ValueError("All numeric fields must be filled.")

        # Convert numeric fields
        no_of_trainings = int(no_of_trainings)
        age = int(age)
        previous_year_rating = float(previous_year_rating)
        length_of_service = int(length_of_service)

        # Create DataFrame for prediction
        input_data = pd.DataFrame([{
            'Department': department,
            'Region': region,
            'Education': education,
            'Gender': gender,
            'Recruitment Channel': recruitment_channel,
            'No Of Trainings': no_of_trainings,
            'Age': age,
            'Previous Year Rating': previous_year_rating,
            'Length Of Service': length_of_service,
            'Awards Won': awards_won,
            'Is Promoted': is_promoted
        }])

        # Predict using the model
        prediction = model.predict(input_data)[0]
        result = "Will Complete Training" if prediction == 1 else "At Risk of Not Completing"
        messagebox.showinfo("Prediction Result", f"Result: {result}")

    except ValueError as e:
        messagebox.showerror("Input Error", str(e))

# Create main window
root = tk.Tk()
root.title("Training Completion Status Predictor")
root.geometry("400x550")

# Dropdowns for categorical fields
department_var = tk.StringVar(root)
department_var.set("Select Department")  # default value
tk.Label(root, text="Department").grid(row=0, column=0)
tk.OptionMenu(root, department_var, *mappings['Department'].keys()).grid(row=0, column=1)

education_var = tk.StringVar(root)
education_var.set("Select Education")
tk.Label(root, text="Education").grid(row=1, column=0)
tk.OptionMenu(root, education_var, *mappings['Education'].keys()).grid(row=1, column=1)

gender_var = tk.StringVar(root)
gender_var.set("Select Gender")
tk.Label(root, text="Gender").grid(row=2, column=0)
tk.OptionMenu(root, gender_var, *mappings['Gender'].keys()).grid(row=2, column=1)

region_var = tk.StringVar(root)
region_var.set("Select Region")
tk.Label(root, text="Region").grid(row=3, column=0)
tk.OptionMenu(root, region_var, *mappings['Region'].keys()).grid(row=3, column=1)

recruitment_var = tk.StringVar(root)
recruitment_var.set("Select Recruitment Channel")
tk.Label(root, text="Recruitment Channel").grid(row=4, column=0)
tk.OptionMenu(root, recruitment_var, *mappings['Recruitment Channel'].keys()).grid(row=4, column=1)

is_promoted_var = tk.StringVar(root)
is_promoted_var.set("Select Promotion Status")
tk.Label(root, text="Is Promoted").grid(row=5, column=0)
tk.OptionMenu(root, is_promoted_var, *mappings['Is Promoted'].keys()).grid(row=5, column=1)

awards_won_var = tk.StringVar(root)
awards_won_var.set("Select Awards Status")
tk.Label(root, text="Awards Won").grid(row=6, column=0)
tk.OptionMenu(root, awards_won_var, *mappings['Awards Won'].keys()).grid(row=6, column=1)

# Numeric fields
tk.Label(root, text="No Of Trainings (1-10)").grid(row=7, column=0)
entry_trainings = tk.Entry(root)
entry_trainings.grid(row=7, column=1)

tk.Label(root, text="Age (20-60)").grid(row=8, column=0)
entry_age = tk.Entry(root)
entry_age.grid(row=8, column=1)

tk.Label(root, text="Previous Year Rating (1.0-5.0)").grid(row=9, column=0)
entry_rating = tk.Entry(root)
entry_rating.grid(row=9, column=1)

tk.Label(root, text="Length Of Service (1-37)").grid(row=10, column=0)
entry_service = tk.Entry(root)
entry_service.grid(row=10, column=1)

# Predict Button
predict_button = tk.Button(root, text="Predict Training Completion Status", command=predict_completion)
predict_button.grid(row=11, columnspan=2, pady=10)

# Instructions
instructions = """
Instructions:
- Choose values from dropdowns.
- Enter only numbers for:
   No Of Trainings, Age, Previous Year Rating, Length Of Service
"""
tk.Label(root, text=instructions, justify=tk.LEFT).grid(row=12, columnspan=2, pady=10)

# Start GUI loop
root.mainloop()