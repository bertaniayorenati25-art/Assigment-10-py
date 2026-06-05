def estimate_arrival(distance_km, weather_condition):
    travel_time = distance_km * 3

    if weather_condition.lower() == "rainy":
        travel_time += 10

    return travel_time

distance_km = float(input("Enter distance (km): "))
weather_condition = input("Enter weather condition: ")

eta = estimate_arrival(distance_km, weather_condition)

print(f"\nEstimated arrival time: {eta} minutes")