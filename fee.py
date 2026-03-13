import pdb

plate_number = 122222
owner = "Owen"
model = "Premo"

# Vehicle rates
vehicle_rates = {
    "suv": 2000,
    "sedan": 1500,
    "truck": 3000,
    "bike": 1000
}

def get_vehicle_rate(v_type):
    return vehicle_rates.get(v_type.lower(), 0)   # returns 0 if type not found


def calculate_parking_fee(vehicle_type, hours):
    rate = get_vehicle_rate(vehicle_type)
    fee = rate * hours
    return fee


# Calculate fee
hours_parked = 5
fee = calculate_parking_fee("sedan", hours_parked)

print("Owner:", owner)
print("Model:", model)
print("Plate Number:", plate_number)
print("Parking Fee:", fee)
