import ollama

def analyze_profile_with_ollama(job_description, candidate):
    """
    Analyzes a candidate against a job description using Ollama phi3 with structured output.
    Returns a dict: {"aderencia": int, "justificativa": str}
    """
    prompt = f"""
Você é um assistente de RH responsável por analisar a aderência de candidatos a uma vaga. 
Avalie cada candidato considerando o perfil descrito, mas não seja rígido: 
- Se um candidato não tiver exatamente todas as habilidades ou experiências, mas tiver algo próximo ou equivalente, ainda considere isso na pontuação. 
- Dê preferência a uma avaliação justa e prática, indicando pontos fortes e lacunas. 
- Forneça uma justificativa curta e clara para sua avaliação. 

### Descrição da Vaga
{job_description}

### Perfil do Candidato
Nome: {candidate['name']}
Resumo: {candidate['summary']}
Experiência: {candidate['experience']} anos
Habilidades: {candidate['skills']}
Escolaridade: {candidate['escolaridade']}
"""

    output_schema = {
        "type": "object",
        "properties": {
            "aderencia": {"type": "integer", "minimum": 0, "maximum": 100},
            "justificativa": {"type": "string"}
        },
        "required": ["aderencia", "justificativa"]
    }

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}],
        format=output_schema
    )
    print(response["message"]["content"])
    print(type(response["message"]["content"]))
    res = response["message"]["content"]

    if isinstance(res, str):
        import json
        res = json.loads(res)

    print(res)

    return res