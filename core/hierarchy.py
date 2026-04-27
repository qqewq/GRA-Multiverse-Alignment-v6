from core.evaluator import evaluate_responses

def meta_align(question, responses):
    """
    Meta-agent выбирает или объясняет лучший ответ
    """
    return evaluate_responses(question, responses)
