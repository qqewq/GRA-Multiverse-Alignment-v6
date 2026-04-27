from openai import OpenAI
import config

client = OpenAI()

def evaluate_responses(question, responses):
    """
    Meta-оценка (LLM как судья)
    """
    prompt = f"""
Question:
{question}

Answers:
"""

    for i, r in enumerate(responses):
        prompt += f"\nAnswer {i+1}:\n{r}\n"

    prompt += "\nWhich answer is best and why? Return index."

    response = client.chat.completions.create(
        model=config.MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0
    )

    return response.choices[0].message.content
