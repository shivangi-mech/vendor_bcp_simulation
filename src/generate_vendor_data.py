# Import the Faker library to generate realistic fake data like names and company names
from faker import Faker

# Import the random module to generate random numbers and make random choices
import random

# Import pandas to organize our data into a table and save it as a CSV file
import pandas as pd

# Import the os module to handle folder/file paths across different operating systems
import os

# Create a Faker object — this is our "fake data generator" tool we'll use throughout the script
fake = Faker()

# Set a random seed so that every time you run this script, you get the same data (good for reproducibility)
random.seed(42)

# Set Faker's seed as well so its random outputs are also consistent across runs
Faker.seed(42)

# Define the total number of vendor rows we want to generate
NUM_VENDORS = 50

# Define the list of vendor categories relevant to an automotive company like Tata Motors
VENDOR_CATEGORIES = ["Steel", "Electronics", "Packaging", "Rubber", "Plastics", "Paint", "Glass", "Logistics"]

# Define a list of realistic cities from key automotive supply countries — India, Germany, Japan, USA, China
VENDOR_CITIES = [
    "Mumbai", "Pune", "Chennai", "Bengaluru", "Ahmedabad", "Hyderabad", "Jamshedpur", "Coimbatore",
    "Stuttgart", "Munich", "Frankfurt", "Hamburg",
    "Tokyo", "Osaka", "Nagoya", "Hiroshima",
    "Detroit", "Chicago", "Houston", "Los Angeles",
    "Shanghai", "Shenzhen", "Guangzhou", "Tianjin"
]

# Define the possible values for whether a backup vendor is available
BACKUP_OPTIONS = ["Yes", "No"]

# Define the three criticality levels that tell us how important a vendor is to operations
CRITICALITY_LEVELS = ["High", "Medium", "Low"]

# Create an empty list to hold each vendor's data as a dictionary (one row per vendor)
vendor_data = []

# Start a loop that runs 50 times — once for each vendor we want to create
for i in range(1, NUM_VENDORS + 1):

    # Generate the Vendor ID in the format V001, V002, ..., V050 using zero-padding
    vendor_id = f"V{i:03d}"

    # Generate a realistic company name using Faker's built-in company name generator
    vendor_name = fake.company()

    # Randomly pick one vendor category from our defined list (Steel, Electronics, etc.)
    vendor_category = random.choice(VENDOR_CATEGORIES)

    # Randomly pick one city from our list of cities across India, Germany, Japan, USA, and China
    vendor_location = random.choice(VENDOR_CITIES)

    # Generate a random Annual Supply Value between ₹50 Lakh (50,00,000) and ₹10 Crore (10,00,00,000)
    annual_supply_value = random.randint(5_000_000, 100_000_000)

    # Generate a random lead time (number of days to receive goods) between 3 and 30
    lead_time_days = random.randint(3, 30)

    # Generate a random delivery success rate as a percentage between 60.0% and 99.9%
    delivery_success_rate = round(random.uniform(60.0, 99.9), 1)

    # Randomly decide if a backup vendor is available — either "Yes" or "No"
    backup_vendor_available = random.choice(BACKUP_OPTIONS)

    # Randomly assign a criticality level — High, Medium, or Low — to each vendor
    criticality_level = random.choice(CRITICALITY_LEVELS)

    # Calculate Reorder Lead Time: it must always be less than Lead Time, so we pick from 2 to (Lead Time - 1)
    # If Lead Time is 3, the minimum possible, we force Reorder Lead Time to 2 to avoid invalid range
    max_reorder = max(2, lead_time_days - 1)

    # Generate the actual Reorder Lead Time Days as a random integer within the safe range
    reorder_lead_time_days = random.randint(2, max_reorder)

    # Bundle all 10 fields for this vendor into a dictionary (a single row of data)
    vendor_row = {
        "Vendor_ID": vendor_id,
        "Vendor_Name": vendor_name,
        "Vendor_Category": vendor_category,
        "Vendor_Location": vendor_location,
        "Annual_Supply_Value_INR": annual_supply_value,
        "Lead_Time_Days": lead_time_days,
        "Delivery_Success_Rate": delivery_success_rate,
        "Backup_Vendor_Available": backup_vendor_available,
        "Criticality_Level": criticality_level,
        "Reorder_Lead_Time_Days": reorder_lead_time_days
    }

    # Append this vendor's dictionary to our master list of all vendor rows
    vendor_data.append(vendor_row)

# Convert the list of dictionaries into a pandas DataFrame — this gives us a proper table structure
df = pd.DataFrame(vendor_data)

# Define the folder path where the CSV file will be saved
output_dir = "data"

# Create the folder (and any parent folders) if they don't already exist — won't raise an error if it exists
os.makedirs(output_dir, exist_ok=True)

# Build the full file path where the CSV will be written
output_path = os.path.join(output_dir, "vendors.csv")

# Save the DataFrame to a CSV file — index=False means we don't write the row numbers (0, 1, 2...) as a column
df.to_csv(output_path, index=False)

# Print a success message so the user knows the file was created and where it is
print(f"✅ Dataset generated successfully!")

# Print the total number of rows and columns created as a quick sanity check
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")

# Print the exact path where the file has been saved
print(f"   Saved to: {output_path}")

# Print a preview of the first 5 rows so the user can immediately see what the data looks like
print("\n--- Preview (first 5 rows) ---")

# Display the first 5 rows of the DataFrame in the terminal
print(df.head())
