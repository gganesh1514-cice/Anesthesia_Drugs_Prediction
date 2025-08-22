import tkinter as tk
from tkinter import ttk, messagebox

class AnesthesiaSelectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Anesthesia Medication Selector")
        self.root.geometry("600x550") # Slightly increased height to accommodate new heading
        self.root.resizable(True, True) # Allow resizing

        # Configure grid for responsiveness
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Create a main frame for padding and better layout
        self.main_frame = ttk.Frame(root, padding="20 20 20 20")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure main_frame grid
        # Adjusted range for rows to account for the new heading label
        for i in range(9): # Heading + 7 input rows + button + result
            self.main_frame.grid_rowconfigure(i, weight=1)
        for i in range(2): # Labels and entries
            self.main_frame.grid_columnconfigure(i, weight=1)

        # Initialize ttk Style
        self.style = ttk.Style()
        # Define a style for the red heading
        self.style.configure("RedHeading.TLabel", foreground="#FF0000", font=("Arial", 18, "bold"))
        # Define a style for general labels (dark blue)
        self.style.configure("AttractiveLabel.TLabel", foreground="#1A5276", font=("Arial", 10))
        # Define a style for the button (custom background and foreground)
        # Note: ttk.Button's background color is theme-dependent.
        # For more direct control over button colors, tk.Button is used below.
        # This style is kept for potential future ttk.Button customization.
        self.style.configure("AttractiveButton.TButton", font=("Arial", 12, "bold"))


        self.create_widgets()

    def create_widgets(self):
        # --- Heading ---
        # Using ttk.Label with a custom style for the red heading
        ttk.Label(self.main_frame, text="C-Labs Bangalore", style="RedHeading.TLabel").grid(
            row=0, column=0, columnspan=2, pady=10, sticky=tk.N
        )

        # --- Input Fields ---
        row_idx = 1 # Start from row 1 after the heading

        # Age
        ttk.Label(self.main_frame, text="Patient Age (years):", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.age_entry = ttk.Entry(self.main_frame)
        self.age_entry.grid(row=row_idx, column=1, sticky=(tk.W, tk.E), pady=5)
        row_idx += 1

        # Weight
        ttk.Label(self.main_frame, text="Patient Weight (kg):", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.weight_entry = ttk.Entry(self.main_frame)
        self.weight_entry.grid(row=row_idx, column=1, sticky=(tk.W, tk.E), pady=5)
        row_idx += 1

        # Systolic BP
        ttk.Label(self.main_frame, text="Systolic BP (mmHg):", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.systolic_bp_entry = ttk.Entry(self.main_frame)
        self.systolic_bp_entry.grid(row=row_idx, column=1, sticky=(tk.W, tk.E), pady=5)
        row_idx += 1

        # Diastolic BP
        ttk.Label(self.main_frame, text="Diastolic BP (mmHg):", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.diastolic_bp_entry = ttk.Entry(self.main_frame)
        self.diastolic_bp_entry.grid(row=row_idx, column=1, sticky=(tk.W, tk.E), pady=5)
        row_idx += 1

        # Sugar Level
        ttk.Label(self.main_frame, text="Sugar Level (mg/dL):", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.sugar_entry = ttk.Entry(self.main_frame)
        self.sugar_entry.grid(row=row_idx, column=1, sticky=(tk.W, tk.E), pady=5)
        row_idx += 1

        # Surgery Type
        ttk.Label(self.main_frame, text="Surgery Type:", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.surgery_types = ["General Surgery", "Cardiac Surgery", "Orthopedic Surgery", "Pediatric Surgery", "Dental Procedure"]
        self.selected_surgery = tk.StringVar(self.root)
        self.selected_surgery.set(self.surgery_types[0]) # default value
        self.surgery_menu = ttk.OptionMenu(self.main_frame, self.selected_surgery, *self.surgery_types)
        self.surgery_menu.grid(row=row_idx, column=1, sticky=(tk.W, tk.E), pady=5)
        row_idx += 1

        # --- Button ---
        # Using tk.Button for more direct control over background color
        self.suggest_button = tk.Button(self.main_frame, text="Suggest Medications",
                                        command=self.suggest_medications,
                                        bg="#3B82F6", fg="white", # Attractive blue background, white text
                                        font=("Arial", 12, "bold"),
                                        relief=tk.RAISED, bd=3, # Add some 3D effect
                                        activebackground="#2563EB", activeforeground="white") # Darker blue on click
        self.suggest_button.grid(row=row_idx, column=0, columnspan=2, pady=20)
        row_idx += 1

        # --- Results Display ---
        ttk.Label(self.main_frame, text="Suggested Medications:", style="AttractiveLabel.TLabel").grid(row=row_idx, column=0, sticky=tk.W, pady=5)
        self.result_text = tk.Text(self.main_frame, height=10, width=50, wrap=tk.WORD, state=tk.DISABLED,
                                   bg="#F0F8FF", fg="#333333", font=("Arial", 10)) # Light blue background for results
        self.result_text.grid(row=row_idx + 1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        # Make the result text area expand with the window
        self.main_frame.grid_rowconfigure(row_idx + 1, weight=2)


    def suggest_medications(self):
        try:
            age = int(self.age_entry.get())
            weight = float(self.weight_entry.get())
            systolic_bp = int(self.systolic_bp_entry.get())
            diastolic_bp = int(self.diastolic_bp_entry.get())
            sugar_level = float(self.sugar_entry.get())
            surgery_type = self.selected_surgery.get()

            medications = []
            notes = []

            # --- Simplified Logic for Medication Suggestion (Illustrative Only) ---

            # Basic Anesthetic Agents
            if age < 12:
                medications.append("Sevoflurane (inhalation)")
                notes.append("Consider lower doses for pediatric patients.")
            elif age >= 65:
                medications.append("Propofol (IV induction), Desflurane/Sevoflurane (maintenance)")
                notes.append("Careful titration for elderly due to reduced organ function.")
            else:
                medications.append("Propofol (IV induction), Sevoflurane/Desflurane/Isoflurane (maintenance)")

            # Muscle Relaxants
            if surgery_type in ["General Surgery", "Orthopedic Surgery", "Cardiac Surgery"]:
                medications.append("Rocuronium/Vecuronium (muscle relaxant)")
                notes.append("Monitor neuromuscular blockade.")
            else:
                medications.append("Succinylcholine (if rapid intubation needed, with caution)")

            # Opioids for Pain Management
            if surgery_type == "Cardiac Surgery":
                medications.append("Fentanyl/Sufentanil (high dose opioid)")
            elif surgery_type == "Orthopedic Surgery":
                medications.append("Fentanyl/Morphine (moderate dose opioid)")
            else:
                medications.append("Fentanyl/Remifentanil (low to moderate dose opioid)")

            # BP Management
            if systolic_bp > 140 or diastolic_bp > 90:
                medications.append("Labetalol/Esmolol (for hypertension)")
                notes.append("Manage hypertension pre-operatively if severe.")
            elif systolic_bp < 90 or diastolic_bp < 60:
                medications.append("Phenylephrine/Ephedrine (for hypotension)")
                notes.append("Address hypovolemia if present.")

            # Sugar Level Management
            if sugar_level > 180:
                medications.append("Insulin (if needed for hyperglycemia)")
                notes.append("Monitor blood glucose closely intra-operatively.")
            elif sugar_level < 70:
                medications.append("Dextrose (if needed for hypoglycemia)")
                notes.append("Correct hypoglycemia before induction.")

            # Anti-emetics
            medications.append("Ondansetron (anti-emetic)")
            notes.append("Prophylactic anti-emetics are often recommended.")

            # Specific Surgery Considerations (Illustrative)
            if surgery_type == "Pediatric Surgery":
                medications.append("Ketamine (for induction/analgesia in specific cases)")
                notes.append("Age-appropriate drug dosages are crucial.")
            elif surgery_type == "Cardiac Surgery":
                medications.append("Midazolam (pre-medication), Vasopressors (for hemodynamic support)")
                notes.append("Maintain hemodynamic stability.")
            elif surgery_type == "Dental Procedure":
                medications.append("Local Anesthetic (e.g., Lidocaine), Nitrous Oxide (for sedation)")
                notes.append("Often performed with conscious sedation or local anesthesia.")


            # Format results
            result_str = "Based on the provided information:\n\n"
            if medications:
                result_str += "Suggested Anesthesia Medications:\n"
                for med in sorted(list(set(medications))): # Use set to remove duplicates, then sort
                    result_str += f"- {med}\n"
            else:
                result_str += "No specific medications suggested based on current rules.\n"

            if notes:
                result_str += "\nImportant Considerations:\n"
                for note in sorted(list(set(notes))): # Use set to remove duplicates, then sort
                    result_str += f"- {note}\n"

            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result_str)
            self.result_text.config(state=tk.DISABLED)

        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values for Age, Weight, BP, and Sugar Level.")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AnesthesiaSelectorApp(root)
    root.mainloop()
