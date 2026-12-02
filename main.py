
from pathlib import Path

# Get prompts folder path
PROMPTS_DIR = Path(__file__).parent / "prompts"


def load_prompt(name, version, ticket):
    """
    Load a prompt from a text file
    and fill the ticket variable.
    """

    filename = f"{name}_v{version}.txt"
    file_path = PROMPTS_DIR / filename

    # Read prompt file
    with open(file_path, "r", encoding="utf-8") as file:
        prompt = file.read()

    # Replace template variable
    prompt = prompt.replace("{ticket}", ticket)

    return prompt


# Sample support ticket
ticket = "I was charged twice"

# Load version 1
print("\n========== CLASSIFIER V1 ==========")

prompt_v1 = load_prompt("classifier", 1, ticket)
print(prompt_v1)


# Load version 2
print("\n========== CLASSIFIER V2 ==========")

prompt_v2 = load_prompt("classifier", 2, ticket)
print(prompt_v2)
