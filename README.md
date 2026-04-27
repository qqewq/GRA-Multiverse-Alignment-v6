https://orcid.org/my-orcid?orcid=0009-0004-1872-1153
https://doi.org/10.5281/zenodo.19826876
# GRA-Multiverse-Alignment v6

Multi-agent reasoning system with GRA (Generative Reasoning Alignment) mechanism.

## Structure

- `core/` — core modules (agents, evaluation, aggregation, hierarchy)
- `experiments/` — runnable experiments
- `prompts/` — prompt templates

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY=sk-...
   ```

3. Run:
   ```bash
   python experiments/run_llm_alignment.py
   ```

## What it does

- Multi-agent reasoning with conflict
- GRA disagreement scoring
- Meta-agent arbitration
- Self-consistency approximation
