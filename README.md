# Clinical Health & Safety Checker 🩺

A modular Python CLI tool that checks drug-to-drug interactions, weight-based medication dosages, body temperature, and resting heart rate.

## Features
- **Drug Interaction Checker:** Flags high-risk combinations (e.g., Ibuprofen + Aspirin, Warfarin + Aspirin) and duplicate entries regardless of input order or capitalization.
- **Weight-Based Dosage Calculator:** Evaluates single-dose safety limits for Paracetamol (`15 mg/kg`) and Ibuprofen (`10 mg/kg`).
- **Vital Signs Monitor:** Classifies body temperature (hypothermia, normal, mild fever, high fever) and resting heart rate (bradycardia, normal, tachycardia).

## Project Structure
- `main.py` — Interactive `while` loop menu and user input handling.
- `dose_check.py` — Modular functions containing the clinical logic and calculations.

## How to Run
1. Clone or download this repository.
2. Open a terminal in the project folder and run:
   ```bash
   python main.py
   ```

> **Disclaimer:** This project is built for educational and programming practice purposes only and is not intended for real medical diagnosis or treatment.
