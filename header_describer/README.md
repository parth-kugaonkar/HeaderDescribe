# README



##### **Overview**



This project automates the process of generating human-readable descriptions for CSV headers, making datasets easier to understand and document. It is particularly useful for clarifying ambiguous or technical column names across different domains such as finance, HR, or education.



The script outputs the descriptions to the console and saves them in output.txt for convenient reference and sharing. For example:



&nbsp;	Invoice\_ID → likely a unique transaction identifier

&nbsp;	Vendor\_Name → the supplier or vendor associated with the transaction



##### **Model Choice**



* The project uses GPT-Neo 125M via Hugging Face. This model is small enough to run locally on CPU, produces more context-aware and accurate text than DistilGPT-2, and does not require cloud API calls. It strikes a balance between output quality, speed, and system requirements.



##### **How to Run**



1.Install dependencies:

pip install transformers torch



2.Place your CSV file (e.g., sample.csv) in the project folder.



3.Run the script:

python header\_describer.py



4.The output will be shown in the terminal and also saved in output.txt



##### **Challenges Faced**



* **Ensuring the model runs locally without GPU or cloud APIs. This was solved by using GPT-Neo 125M, which is small enough to run efficiently on CPU.**
* **Controlling GPT-Neo outputs, which sometimes generated overly long or off-topic text. This was addressed by setting maximum token limits, cleaning the text, and truncating to the first sentence.**





