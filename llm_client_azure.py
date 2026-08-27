import os
from openai import AzureOpenAI

class AzureLLMClient:
    def __init__(self, deployment_name):
        self.deployment_name = deployment_name
        
        self.client = AzureOpenAI(
            api_key = os.environ.get('AZURE_OPENAI_API_KEY'),
            api_version= os.environ.get('AZURE_OPENAI_API_VERSION'),
            azure_endpoint= os.environ.get('AZURE_OPENAI_ENDPOINT')
        )
        
    def process_text(self, prompt):
        response = self.client.chat.completions.create(
            model = self.deployment_name,
            messages= [
                {"role" : "user", "content" : prompt}
            ]
        )
        return response.choices[0].message.content