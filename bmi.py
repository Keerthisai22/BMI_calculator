def calculate_bmi(weight,height):
    if height<=0:
        return "Invalid height,Must be greater than 0."
    bmi=weight/(height**2)
    bmi=round(bmi,2)
    if bmi<18.5:
        category="under weight"
    elif 18.5<=bmi<24.9:
        category="Normal weight"
    elif 25<=bmi<29.9:
        category="verweight"   
    else:
        category="Obese" 
    return f"your BMI is {bmi}({category})"
try:
    weight=float(input("Enter your weight in kg:"))  
    height=float(input("Enter your height in m:"))   
    result=calculate_bmi(weight,height) 
    print(result) 
except ValueError:
    print("please enter valid number for weight and height.")  

      