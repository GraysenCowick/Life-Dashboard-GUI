

import tkinter as tk


user_add_meal = []
user_add_workout = []
user_add_water = []
user_add_accomplishment = []



root = tk.Tk()
root.title("Life dashboard")
root.geometry("500x400")





def log_meal():
    meal = meal_entry.get()
    user_add_meal.append(meal)
    meal_entry.delete(0, tk.END)
    meal_output_label.config(text=f"Meals: {user_add_meal}")

meal_label = tk.Label(root, text="Enter Meal:")
meal_label.pack()

meal_entry = tk.Entry(root)
meal_entry.pack()

meal_log_button = tk.Button(root, text="Log Meal", command=log_meal)
meal_log_button.pack()

meal_output_label = tk.Label(root, text="Meals: []")
meal_output_label.pack()





def log_workout():
    workout = workout_entry.get()
    user_add_workout.append(workout)
    workout_entry.delete(0, tk.END)
    workout_output_label.config(text=f"Workouts: {user_add_workout}")

workout_label = tk.Label(root, text="Enter Workout: ")
workout_label.pack()

workout_entry = tk.Entry(root)
workout_entry.pack()

workout_log_button = tk.Button(root, text="Log Workout", command=log_workout)
workout_log_button.pack()

workout_output_label = tk.Label(root, text="Workouts: []")
workout_output_label.pack()


def log_water():
    water = water_entry.get()
    user_add_water.append(water)
    water_entry.delete(0, tk.END)
    water_output_label.config(text=f"Waters: {user_add_water}")

water_label = tk.Label(root, text="Enter Water: ")
water_label.pack()

water_entry = tk.Entry(root)
water_entry.pack()

water_log_button = tk.Button(root, text="Log Water", command=log_water)
water_log_button.pack()

water_output_label = tk.Label(root, text="Waters: []")
water_output_label.pack()






def log_accomplishment():
    accomplishment = accomplishment_entry.get()
    user_add_accomplishment.append(accomplishment)
    accomplishment_entry.delete(0, tk.END)
    accomplishment_output_label.config(text=f"Accomplishments: {user_add_accomplishment}")

accomplishment_label = tk.Label(root, text="Enter Accomplishment: ")
accomplishment_label.pack()

accomplishment_entry = tk.Entry(root)
accomplishment_entry.pack()

accomplishment_log_button = tk.Button(root, text="Log Accomplishment", command=log_accomplishment)
accomplishment_log_button.pack()

accomplishment_output_label = tk.Label(root, text="Accomplishments: []")
accomplishment_output_label.pack()
    

    








root.mainloop()