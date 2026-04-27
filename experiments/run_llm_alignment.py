from core.llm_agent import LLMAgent
from core.gra_loss import disagreement_score
from core.aggregator import aggregate
from core.hierarchy import meta_align
import config

# =========================
# ВОПРОС (конфликтная задача)
# =========================

question = "Is AI alignment possible? Give a deep technical argument."

# =========================
# АГЕНТЫ
# =========================

agents = [LLMAgent(temp) for temp in config.TEMPERATURES]

responses = []

for i, agent in enumerate(agents):
    r = agent.generate(question)
    responses.append(r)
    print(f"\n--- Agent {i} ---\n{r}\n")

# =========================
# GRA: оценка конфликта
# =========================

score = disagreement_score(responses)
print("\nDisagreement score:", score)

# =========================
# META (иерархия)
# =========================

meta = meta_align(question, responses)
print("\n=== META DECISION ===\n", meta)

# =========================
# АГРЕГАЦИЯ
# =========================

final = aggregate(responses)
print("\n=== AGGREGATED ===\n", final)
