import csv

# Define file paths
input_file = "transactions.txt"
output_file = "cleaned_financial_data.csv"

print("--- Starting Command-Line Data Parser ---")

try:
    # Open and read the raw text file
    with open(input_file, "r") as txt_file:
        lines = txt_file.readlines()

    parsed_data = []
    total_revenue = 0.0
    count = 0

    # Process each line of data
    for line in lines:
        # Strip invisible spaces and skip empty lines
        cleaned_line = line.strip()
        if not cleaned_line:
            continue
            
        # Split the text line by commas
        name, date, price_str = cleaned_line.split(",")
        
        # Clean up extra spaces around the extracted text
        name = name.strip()
        date = date.strip()
        price = float(price_str.strip()) # Convert the price text to a decimal number
        
        # Add to math totals
        total_revenue += price
        count += 1
        
        # Save the organized data into our list
        parsed_data.append([name, date, price])

    # Calculate the average transaction size
    average_spend = total_revenue / count if count > 0 else 0

    # Write the organized data into a clean spreadsheet CSV file
    with open(output_file, "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        
        # Write column headers
        writer.writerow(["Client Name", "Transaction Date", "Amount ($)"])
        
        # Write the cleaned rows of data
        writer.writerows(parsed_data)
        
        # Write blank rows and a summary section at the bottom
        writer.writerow([])
        writer.writerow(["Summary Report", "", ""])
        writer.writerow(["Total Transaction Count:", "", count])
        writer.writerow(["Total Revenue ($):", "", round(total_revenue, 2)])
        writer.writerow(["Average Transaction ($):", "", round(average_spend, 2)])

    print(f"Success! Processed {count} items.")
    print(f"Spreadsheet saved as: {output_file}")

except FileNotFoundError:
    print(f"Error: Could not find '{input_file}' on your Desktop.")
except Exception as e:
    print(f"An error occurred: {e}")

input("\nPress Enter to exit the program...")
