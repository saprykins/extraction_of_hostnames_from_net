import pandas as pd
import re

# Read the Excel file
df = pd.read_excel('data.xlsx')

# List to store output rows
output_rows = []

# Regex pattern to match hostnames: starts with letters, contains alphanumeric
# This will match strings like wjbwww0t01, lapgud03, ppafapfelweb01, etc.
hostname_pattern = r'\b([a-zA-Z]+[a-zA-Z0-9]*)\b'

for idx, row in df.iterrows():
    id_value = row['id']
    member_names_value = row['member_names']
    
    # Convert to string and handle NaN/empty values
    if pd.isna(member_names_value):
        member_names_str = ""
    else:
        member_names_str = str(member_names_value)
    
    # Find all potential hostnames
    matches = re.findall(hostname_pattern, member_names_str)
    
    # Filter to keep only hostnames (must contain at least one digit)
    hostnames = []
    for match in matches:
        if any(char.isdigit() for char in match):
            # Remove port if attached (split by ':' and take first part)
            hostname = match.split(':')[0]
            hostnames.append(hostname)
    
    # Deduplicate within the same ID while preserving order
    seen = set()
    unique_hostnames = []
    for hostname in hostnames:
        if hostname not in seen:
            seen.add(hostname)
            unique_hostnames.append(hostname)
    
    # If hostnames found, create a row for each
    if unique_hostnames:
        for hostname in unique_hostnames:
            output_rows.append({
                'id': id_value,
                'member_names': member_names_value,
                'member_name': hostname
            })
    else:
        # No hostname found, include ID with empty member_name
        output_rows.append({
            'id': id_value,
            'member_names': member_names_value,
            'member_name': ''
        })

# Create output DataFrame
output_df = pd.DataFrame(output_rows)

# Save to CSV
output_df.to_csv('output.csv', index=False)

print(f"Processing complete! Created {len(output_df)} rows in output.csv")
print(f"Processed {len(df)} rows from data.xlsx")
