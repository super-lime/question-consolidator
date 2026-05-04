import requests
import urllib3
import time
import random
from pathlib import Path
import sys

def scraper(questionbankurl, count, headers, post_body, interval):
    # Suppress InsecureRequestWarning
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    # Initialize session for requests
    session = requests.Session()

    # Main loop
    for i in range(1, count + 1):

        print(f"Accessing question: {i}")

        # URL takes the inputted url and directly replaces <qno> with the current question number (variable i)
        URL = questionbankurl.replace("<qno>", str(i))
        
        # Send the request to the question url and obtain response. Exit the program if there are 3 errors in a row.
        for attempt in range(3):
            try:
                response = session.post(URL, data=post_body, headers=headers, timeout=30, verify=False)
                break
            except requests.exceptions.RequestException as e:
                if attempt == 2:
                    print("ERROR: 3 consecutive fails. Exiting...")
                    sys.exit(1)
                delay = max(5, random.gauss(interval, 3))
                print(f"WARNING: Attempt {attempt+1} failed: {e}. Retrying in {delay:.2f} seconds...")
                time.sleep(delay)

        # Save the html response to a file for later processing
        output_dir = Path(f"output\\{questionbankurl}")
        output_dir.mkdir(exist_ok=True)
        filename = output_dir / f"question_{i}.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(response.text)

        print(f"  Full response saved to {filename}")
        
        delay = max(5, random.gauss(interval, 3))
        print(f"   Waiting {delay:.2f} seconds...")
        time.sleep(delay)

    print("## Scraper completed.")