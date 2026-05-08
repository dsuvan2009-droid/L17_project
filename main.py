import math
angle = float(input("Enter an angle in degrees: "))
print("Which trigonometric function would you like to calculate?" \
"n1. Sine\n2. Cosine\n3. Tangent")
choice = int(input("Enter your choice (1-3): "))

def calculate_sin(angle):
    radians = math.radians(angle)
    sine_value = math.sin(radians)
    
    return sine_value
sine_result = calculate_sin(angle)

def calculate_cos(angle):
    radians = math.radians(angle)
    cosine_value = math.cos(radians)
    
    return cosine_value
cosine_result = calculate_cos(angle)

def calculate_tan(angle):
    radians = math.radians(angle)
    tangent_value = math.tan(radians)
    
    return tangent_value
tangent_result = calculate_tan(angle)

print("The result is: ")
if choice == 1:
    print(f"Sine of {angle} degrees: {sine_result}")
elif choice == 2:
    print(f"Cosine of {angle} degrees: {cosine_result}")
elif choice == 3:
    print(f"Tangent of {angle} degrees: {tangent_result}")
else:
    print("Invalid choice. Please select a number between 1 and 3.")