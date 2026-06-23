import pandas as pd
import matplotlib.pyplot as plt

try:
    # Original climate data
    data = {
        'Year': [2000, 2005, 2010, 2015, 2020],
        'Temperature (°C)': [14.3, 14.5, 14.6, 14.8, 15.1],
        'Sea Level (mm)': [3.1, 3.4, 3.8, 4.2, 4.8],
        'CO2 Emissions (ppm)': [370, 380, 390, 400, 412]
    }

    df = pd.DataFrame(data)

    # Create data for all years from 2000 to 2020
    full_years = pd.DataFrame({'Year': range(2000, 2021)})
    df_full = pd.merge(full_years, df, on='Year', how='left')

    # Fill missing values using interpolation
    df_full.interpolate(method='linear', inplace=True)
    df_full.bfill(inplace=True)
    df_full.ffill(inplace=True)

    # User input
    year = int(input("Enter any year between 2000 and 2020: "))

    if 2000 <= year <= 2020:

        row = df_full[df_full['Year'] == year]

        temp = row['Temperature (°C)'].values[0]
        sea = row['Sea Level (mm)'].values[0]
        co2 = row['CO2 Emissions (ppm)'].values[0]

        # Climate condition
        if temp < 14.4:
            condition = "Normal"
        elif temp < 14.6:
            condition = "Warning"
        elif temp < 14.8:
            condition = "Alert"
        elif temp < 15.0:
            condition = "Critical"
        else:
            condition = "Emergency"

        # Report
        print("\nCLIMATE REPORT")
        print("-" * 40)
        print("Year               :", year)
        print("Temperature        :", round(temp, 2), "°C")
        print("Sea Level Rise     :", round(sea, 2), "mm")
        print("CO2 Emissions      :", round(co2), "ppm")
        print("Climate Condition  :", condition)

        # Graph
        labels = ["Temperature", "Sea Level", "CO2"]
        values = [temp, sea, co2]

        plt.figure(figsize=(8, 5))
        bars = plt.bar(labels, values)

        plt.title("Climate Indicators for Year " + str(year))
        plt.xlabel("Indicators")
        plt.ylabel("Values")

        # Display values on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width()/2,
                height,
                str(round(height, 2)),
                ha='center'
            )

        plt.tight_layout()

        # Save graph
        filename = "climate_report_" + str(year) + ".png"
        plt.savefig(filename)

        print("\nGraph saved as:", filename)

        # Show graph window in IDLE
        plt.show()

    else:
        print("Please enter a year between 2000 and 2020.")

except ValueError:
    print("Please enter a valid year.")

except Exception as e:
    print("Error:", e)
