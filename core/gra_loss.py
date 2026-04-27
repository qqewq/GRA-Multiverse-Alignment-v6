def disagreement_score(responses):
    """
    Простейшая метрика: различие по длине + уникальность
    (можно заменить на embedding distance)
    """
    scores = []

    for i in range(len(responses)):
        for j in range(i+1, len(responses)):
            diff = abs(len(responses[i]) - len(responses[j]))
            scores.append(diff)

    return sum(scores) / (len(scores) + 1e-6)
