# header_describer.py
"""
Reads CSV headers and generates short descriptive text for each header
using a local open-source model (no cloud API calls).
"""

import csv
from transformers import pipeline


def read_csv_headers(filename: str):
    """Reads the first line (headers) from a CSV file."""
    with open(filename, "r", newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f)
        headers = next(reader)  # first row only
    return headers


def generate_descriptions(headers, generator):
    """
    Generates short descriptive texts for each header using a text generation pipeline.
    """
    descriptions = {}
    for header in headers:
        prompt = f"The field '{header}' usually refers to"
        result = generator(
            prompt,
            max_new_tokens=25,      # keep descriptions short
            num_return_sequences=1,
            pad_token_id=generator.tokenizer.eos_token_id,
        )
        text = result[0]["generated_text"]

        # Clean output: remove prompt
        description = text.replace(prompt, "").strip()

        # Keep only first sentence
        if "." in description:
            description = description.split(".")[0] + "."

        # Fallback if empty
        if not description:
            description = "Description not available."

        descriptions[header] = description
    return descriptions


def save_output(descriptions, filename="output.txt"):
    """Saves descriptions to a text file."""
    with open(filename, "w", encoding="utf-8") as f:
        for key, desc in descriptions.items():
            f.write(f"{key} → {desc}\n")


def main():
    input_csv = "input.csv"  # Replace with your CSV path

    # Load GPT-Neo 125M (local model)
    generator = pipeline("text-generation", model="EleutherAI/gpt-neo-125M")

    headers = read_csv_headers(input_csv)
    descriptions = generate_descriptions(headers, generator)

    # Output to console
    for key, desc in descriptions.items():
        print(f"{key} → {desc}")

    # Save to file
    save_output(descriptions)


if __name__ == "__main__":
    main()
