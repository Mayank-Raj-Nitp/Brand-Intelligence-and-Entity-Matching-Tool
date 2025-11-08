import pandas as pd
from fuzzywuzzy import fuzz # Library for fuzzy string matching (simulates AI Agent matching)
import re
import requests # Used for simulating data fetching from platforms

# --- 1. Data Collection & Sourcing Simulation ---
def simulate_brand_data():
    """Simulates collecting initial brand names and possible variations."""
    data = {
        'Brand_Name_Amazon': ['DeepThought US', 'Kringle A.I.', 'Grow Pital Inc', 'IPx FinTech', 'EvoNexis Ltd'],
        'Revenue': [500000, 150000, 750000, 300000, 900000]
    }
    return pd.DataFrame(data)
  
# Simulate a register of known company names (Source data for matching)
def simulate_registered_companies():
    """Simulates a database of officially registered company names."""
    return [
        'DeepThought CultureTech Ventures Private Limited', 
        'Kringle AI Solutions Inc.', 
        'Growpital Technologies Private Limited', 
        'IPx Technologies',
        'EvoNexis, LLC',
        'Zeno Talent Solutions'
    ]

# --- 2. AI Agent Simulation for Entity Matching (Responsibility 2) ---
def match_brands_with_companies(brands_df, companies_list, threshold=85):
    print(f"--- Starting AI-Agent Match Process (Threshold: {threshold}) ---")
    brands_df['Matched_Company_Name'] = None
    brands_df['Match_Confidence'] = 0
    
    for index, row in brands_df.iterrows():
        amazon_name = row['Brand_Name_Amazon']
        best_match = (None, 0)
        
        for company in companies_list:
            # Calculate fuzzy similarity ratio (simulating a simple NLP/AI metric)
            score = fuzz.ratio(amazon_name.lower(), company.lower())
            
            if score > best_match[1]:
                best_match = (company, score)
        
        # Applying confidence threshold
        if best_match[1] >= threshold:
            brands_df.loc[index, 'Matched_Company_Name'] = best_match[0]
            brands_df.loc[index, 'Match_Confidence'] = best_match[1]
        else:
            print(f"INFO: '{amazon_name}' rejected (Score: {best_match[1]}).")
            
    print("--- Matching Complete ---")
    return brands_df

# --- 3. Decision Maker Fetching Simulation  ---
def fetch_decision_maker_details(matched_df):
    def simulate_api_call(company_name):
        # In a real scenario, this would be an API call (e.g., requests.get(API_URL))
        # We use a lookup for demonstration
        lookup = {
            'DeepThought CultureTech Ventures Private Limited': {'name': 'Vivek Sharma', 'title': 'CEO', 'email': 'v.sharma@dt.com'},
            'Kringle AI Solutions Inc.': {'name': 'Jane Doe', 'title': 'Product Owner', 'email': 'jane.d@kringle.ai'},
            'Growpital Technologies Private Limited': {'name': 'Rajesh Kumar', 'title': 'VP Strategy', 'email': 'r.kumar@growpital.com'},
        }
        return lookup.get(company_name)

    results = []
    print("\n--- Simulating Data Fetching from Rocketreach/Platform ---")
    
    for index, row in matched_df.iterrows():
        company = row['Matched_Company_Name']
        if pd.isna(company):
            continue

        details = simulate_api_call(company)
        
        if details:
            # Prescribed Schema (Fulfills the schema requirement)
            results.append({
                'Company_Name': company,
                'Decision_Maker_Name': details['name'],
                'Decision_Maker_Title': details['title'],
                'Decision_Maker_Email': details['email'],
                'Source_Brand_Amazon': row['Brand_Name_Amazon']
            })
            print(f"FETCHED: {details['name']} for {company}")
            
    return pd.DataFrame(results)

# --- Execution ---
if __name__ == "__main__":
    # 1.data sourcing
    amazon_brands_df = simulate_brand_data()
    registered_companies = simulate_registered_companies()
    
    # 2. Performing entity matching
    matched_df = match_brands_with_companies(amazon_brands_df, registered_companies)
    
    # 3. Fetch decision maker details and structure output
    final_output_df = fetch_decision_maker_details(matched_df)
    
    # Display results
    print("\n--- Final Matched and Enriched Data (Google Sheets Ready) ---")
    print(final_output_df.to_markdown(index=False))
    
    print("\n--- Example of Raw Brand Library for Google Sheets ---")
    print(amazon_brands_df.to_markdown(index=False))
    
    # Note: For real-world use, install: pip install pandas fuzzywuzzy requests python-Levenshtein
