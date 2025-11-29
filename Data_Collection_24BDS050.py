# Data Collection Pipeline (Phase 1)
# Name: Nitish Naveen
# Roll No: 24BDS050
# GEN AI

#importing necessary libraries
import os
import time
import requests                                                                                                                                         # type: ignore
from bs4 import BeautifulSoup                                                                                                                                       # type: ignore

#defining a constant for output folder
OUTPUT_FOLDER = "Raw_Data"

#defining functions for setup, scraping, and saving data

#creates output folder if it doesn't exist
def setup_environment():
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
        print(f"Verified folder: {OUTPUT_FOLDER}")

#function to scrape text from a given URL
def scrape_url(url):
    #using headers to mimic a real browser request so as to solve 403 errors
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        print(f"Contacting: {url[:50]}")
        #sending GET request to the URL with 15 seconds timeout
        response = requests.get(url,headers=headers,timeout=15)
        response.raise_for_status()
        
        #parsing HTML content from webpage with <p> tags i.e. paragraph tags
        soup = BeautifulSoup(response.content,'html.parser')
        paragraphs = soup.find_all('p')
        
        #checking if any paragraph text was found
        if not paragraphs:
            print("Warning: No paragraph text found.")
            return None
            
        # Clean and join text extrcted from paragraphs which had <p> tags
        text_content = "\n\n".join([p.get_text().strip() for p in paragraphs if p.get_text().strip()])
        #returning the cleaned text content
        return text_content
    
    #fallback if an error occurs during scraping
    except Exception as e:
        print(f"Error scraping URL: {e}")
        return None


#function to save scraped text to a file
def save_to_file(filename,content,url):
    #Saves text to a file named RoleModelName_SourceLabel.txt
    filepath = os.path.join(OUTPUT_FOLDER,f"{filename}.txt")
    
    #writing metadata like Source URL and Scrape date and content to the file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"Source URL:{url}\n")
        f.write(f"Scraped Date:{time.strftime('%Y-%m-%d')}\n")
        f.write("="*50+"\n\n")
        f.write(content)

    #confirmation message
    print(f"Saved:{filepath}")


#main interactive loop for data collection
def main():
    print("Starting RoleModelConnect Data Pipeline (24BDS050)...\n")
    #setting the environment
    setup_environment()
    
    while True:
        print("\n" + "-"*40)
        #Asks for Role Model Name
        role_model_name = input("Enter Role Model Name (or type 'exit' to quit): ").strip()
        
        #getting out of the loop if user types 'exit'
        if role_model_name.lower() == 'exit':
            break

        #validating non-empty name input    
        if not role_model_name:
            print("Name cannot be empty.")
            continue
            
        #Loops for URLs for this specific person
        while True:
            print(f"\nAdding Source for {role_model_name}")
            url = input("Enter URL (or press Enter to finish this person): ").strip()
            
            #fallback if no URL is provided
            if not url:
                break # Exit the URL loop and go back to Name loop
            
            #We need a label to maintain your naming convention (Name_Label.txt)
            source_label = input("Enter Source Label (e.g., Technori_Dennys): ").strip()
            
            #Source label validation or name for the file which will be created in Raw_Data folder
            if not source_label:
                print("Source Label is required for filename generation.")
                continue

            #Constructs the filename using source label only as per input using Readme.md as it is self-explanatory
            filename = f"{source_label}"
            
            #Performs Scrape & Save
            content = scrape_url(url)
            
            #Saving to the Raw_Data folder only if content is valid and has at least 100 characters so it would be easy to create json files later
            if content and len(content) > 100:
                save_to_file(filename, content, url)
            else:
                print(f"Warning: Content too short or empty.")
            
            #Adding delay of 1 sec to avoid overloading the server and smoother scraping without getting blocked
            time.sleep(1)

    print("\nPipeline successfully executed. Check your 'Raw_Data' folder.")

if __name__ == "__main__":
    main()