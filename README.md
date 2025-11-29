# RoleModelConnect - Data Pipeline Project
**Student Name:** Nitish Naveen
**Roll Number:** 24BDS050
**Course:** Gen AI

## Project Overview
This project implements a 2-stage data pipeline to collect and curate inspirational stories from role models.
- **Phase 1 (Collection):** Automated Python script to scrape unstructured text from web sources.
- **Phase 2 (Curation):** Manual curation of structured JSON entries with strict traceability to the raw text.

## Pipeline Instructions
### Phase 1: Data Collection
1. Open the folder `RoleModelConnect_Project`.
2. Run the script `Data_Collection_24BDS050.ipynb`.
3. The script is **fully automated**. It iterates through a user-defined dictionary of high-quality sources for **Jensen Huang** and **Arvind Krishna**.
4. URLs used for:
(a)JENSEN HUANG (NVIDIA)
    "JensenHuang_Technori_Dennys": "https://technori.com/news/fast-food-confessions-what-i-learned-from-jensen-huangs-dennys-days/",
    "JensenHuang_Biography_britannica": "https://www.britannica.com/money/Jensen-Huang",
    "JensenHuang_WartimeCEO_Bankruptcy": "https://wartimeceostories.com/p/how-nvidia-escaped-near-death-3x-and-emerged-stronger",

(b)ARVIND KRISHNA (IBM)
    "ArvindKrishna_Bio_IIT_Kanpur": "https://www.iitk.ac.in/eea/blogs/blog-arvind.html",
    "ArvindKrishna_AI_Quantum_talk_time": "https://time.com/7263217/ibm-ceo-arvind-krishna-interview/" 

**NOTE: HOW TO USE URLS IN SHELL**
For example if given, "ArvindKrishna_AI_Quantum_talk_time": "https://time.com/7263217/ibm-ceo-arvind-krishna-interview/"
Then first use the name in shell: >>>ARVIND KRISHNA
Then use URL as: https://time.com/7263217/ibm-ceo-arvind-krishna-interview/
Then use source_label as: ArvindKrishna_AI_Quantum_talk_time

5. Output: Raw text files are saved in the `/Raw Data/` folder.

### Phase 2: Traceability & Curation
1. JSON entries are located in `/Generated JSON Entries/`.
2. Each JSON file contains a `Source_Reference` field pointing to the specific filename in `/Raw Data/`.
3. The `Key_Quote_or_Insight` in every JSON file can be found in the corresponding text file.

## Challenges & Solutions
- **Challenge:** Some websites returned `403 Forbidden` errors due to bot protection while some websites didn't give enough metadata as per the use case. Error 406 was also arising on occasions leading to not proper scraping.
- **Solution:** I implemented a `User-Agent` header in the Python request to mimic a real browser and replaced unstable sources with reliable academic and news sources. To tackle metadata issue I searched other webpages and found them. I reduced time.sleep(3) to 1 second i.e. time.sleep(1)


**HOW TO RUN  THE SCRIPT**
#Considering you already have latest version of python installed in your local device if not install and set up python first
Step-1: Open Terminal
Step-2: Type the following commands in terminal
>>>pip install requests bs4
>>>python Data_Collection_24BDS050.py

Then, fill in the details accordingly in terminal using Readme.md URLs and names as mentioned in "Phase1: Data Collection"

Check "Raw_Data" folder to find raw automatically generated .txt files after scraping from those URLs with appropriate name

**ACKNOWLEDGEMENT**
I would like to thanks IIIT Dharwad for providing necessary resources and Dr. Sunil Saumya Sir, Assistant Professor, IIIT Dharwad, for his unwavering support and guidance through the project.