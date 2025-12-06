import requests as req
from datetime import datetime, timedelta
import pandas as pd
import time  # <--- 1. Import time

def run_scraper():
    url = 'https://pasig-marikina-tullahanffws.pagasa.dost.gov.ph/rainfall/detail_list.do'

    # 2. Define the User-Agent Headers
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
        "Referer": "https://pasig-marikina-tullahanffws.pagasa.dost.gov.ph/" # Added Referer as extra disguise
    }

    start_time = datetime(2025, 11, 25, 0, 0)
    end_time = datetime(2025, 12, 2, 8, 50)

    all_rows = []
    obscd = 11102102
    
    current = end_time

    print("Starting scrape...")

    while current >= start_time: 
        timestamp = current.strftime("%Y%m%d%H%M")
        
        # Print progress so you don't stare at a blank screen
        print(f"Fetching data for: {timestamp}") 

        payload = {
            "obscd": obscd,
            "ymdhm": timestamp
        }
        
        try:
            # 3. Add 'headers=headers' here
            resp = req.post(url, data=payload, headers=headers) 
            
            # Check if the request was actually successful
            if resp.status_code == 200:
                data = resp.json()
                if isinstance(data, list) and len(data) > 0:
                    all_rows.extend(data)
            else:
                print(f"Error {resp.status_code} for {timestamp}")

        except Exception as e:
            print(f"Failed to fetch {timestamp}: {e}")

        current -= timedelta(minutes=60)
        
        # 4. Sleep for 2 seconds between loops
        time.sleep(2) 

    # Save logic
    if all_rows:
        df = pd.DataFrame(all_rows)
        df.to_csv("historical_rain_fall.csv", index=False)
        print("Success! File saved as historical_rain_fall.csv")
    else:
        print("No data found.")

# This allows you to run this file directly OR import it later
if __name__ == "__main__":
    run_scraper()