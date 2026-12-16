def mup(drugs_name):
    ola=drugs_name.strip().lower()
    return ola

def clean_name():
    alaska=input("enter d1:")
    ama=input('enter d2:')
    d1=mup(alaska)
    d2=mup(ama)
    pair={d1,d2}

    if pair=={"ibuprofen", "aspirin"}:
        return 'HIGH RISK:Increase rick of stomach bleeding.'
    elif  pair == {"warfarin", "aspirin"}:
        return 'HIGH RISK:Severe bleeding risk.'
    elif pair == {"lisinopril", "potassium"}:
        return "HIGH RISK: Can cause dangerously high potassium levels."
    elif pair == {"sildenafil", "nitroglycerin"}:
        return "CRITICAL WARNING: Causes severe drop in blood pressure."
    elif d1==d2:
        return 'WARNING:Duplicate medication entered.'
    else:
        return "SAFE: No major interaction found in database."




def check_paracetamol_dose():
    tata=float(input('enter the dose:'))
    birla=float(input('enter the weight:'))
    max_safe_dose=birla*15

    if tata>max_safe_dose:
        return f"OVERDOSE WARNING: Max single dose for {birla}kg is {max_safe_dose}mg."

    return f"SAFE: {tata}mg is within the {max_safe_dose}mg limit."





def check_ibuprofen_dose():
    ibuprofen1=float(input('enter dose: '))
    ibuprofen2=float(input('enter weight: '))
    max_safe_dose=ibuprofen2*10

    if ibuprofen1>max_safe_dose:
        return f"OVERDOSE WARNING: Max single dose for {ibuprofen2}kg is {max_safe_dose}mg."

    return f"SAFE: {ibuprofen1}mg is within the {max_safe_dose}mg limit."



def check_fever():
    temp=float(input('enter temp: '))
    if temp >= 39.0:
        return "HIGH FEVER: Seek medical attention."
    elif temp >= 37.5:
        return "MILD FEVER: Rest and stay hydrated."
    elif temp < 35.0:
        return "LOW TEMPERATURE (Hypothermia warning)."
    return "NORMAL: Body temperature is healthy."


def check_heart_rate():
    heartrate=int(input('enter poosible Heart Rate: '))
    if heartrate > 100:
        return "HIGH (Tachycardia): Resting heart rate is above normal."
    elif heartrate < 60:
        return "LOW (Bradycardia): Resting heart rate is below normal."
    return "NORMAL: Resting heart rate is between 60-100 bpm."

