import json
from schemas import DealRecord
from llm_client import GoogleLLMClient

# 1. Initialize the Object
my_ai_tool = GoogleLLMClient("gemini-3.6-flash")

# 2. The Data
email_text = "Deal 1: TechCorp signed for 50000 yesterday, they are currently active with the engineering team. Deal 2: inactive contract with global dynamics for 120000. dept was hr. Deal 3: marketing dept closed Omega ltd for 75000 dollars. status: active."

# 3. The Strict Prompt
prompt = f"Read the following email text: {email_text}. Extract the data into a JSON array (list) of objects. You MUST use these exact keys: client_name, contract_value, is_active, department. Do not use Markdown formatting."

# 4. Execute the Engine
print("Sending data to Google...")
raw_ai_text = my_ai_tool.process_text(prompt)

# 5. Parse the JSON string into a Python list
parsed_list = json.loads(raw_ai_text)

# 6. The Validation Loop
print("\n--- Validated Database Records ---")
for deal_dict in parsed_list:
    # Unpack each dictionary into the Pydantic bouncer
    final_record = DealRecord(**deal_dict)
    print(final_record)