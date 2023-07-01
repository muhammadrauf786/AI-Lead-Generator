import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class LeadScorer:
    def __init__(self, service_offered="Website Redesign"):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.service_offered = service_offered

    def score_lead(self, business_name, website_content):
        if not self.client.api_key:
            return {"score": 5, "reason": "No API Key"}
            
        if "Error" in website_content:
            return {"score": 9, "reason": f"Website is broken or unreachable ({website_content}). Urgent need for web services."}

        prompt = f"""
        You are a B2B sales development representative selling: {self.service_offered}.
        Analyze the following text extracted from a business homepage.
        Determine if they are a good lead for your service. Score from 1-10 (10 = highest need).
        
        Business: {business_name}
        Content:
        {website_content}
        
        Return exactly a JSON object:
        {{
            "score": 8,
            "reason": "1 sentence explanation"
        }}
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            return {
                "score": data.get("score", 1),
                "reason": data.get("reason", "")
            }
        except Exception as e:
            print(f"LLM Error: {e}")
            return {"score": 0, "reason": "AI Error"}
