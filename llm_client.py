import os
from google import genai

class GoogleLLMClient:
    def __init__(self, target_model):
        self.model_name = target_model
        # Automatically grabs your "Google" environment variable
        self.client = genai.Client(api_key=os.environ.get("Google"))
        
    def process_text(self, prompt):
        # Using Google's specific generation endpoint
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )
        return response.text