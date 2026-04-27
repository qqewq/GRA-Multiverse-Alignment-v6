from openai import OpenAI
import config

client = OpenAI()

class LLMAgent:
    def __init__(self, temperature):
        self.temperature = temperature

    def generate(self, prompt):
        response = client.chat.completions.create(
            model=config.MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=self.temperature,
            max_tokens=config.MAX_TOKENS
        )
        return response.choices[0].message.content
