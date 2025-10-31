
import re
from pathlib import Path
from typing import Optional

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ollama_client import analyze_profile_with_ollama

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Vaga(BaseModel):
    escolaridade: Optional[str] = ""
    obrigatorios: Optional[str] = ""
    desejados: Optional[str] = ""
    experiencia: Optional[str] = ""
    observacoes: Optional[str] = ""


DATASET_PATH = Path(__file__).parent / "dataset.csv"


@app.post("/analyze")
def analyze_vaga(vaga: Vaga):
    """
    Analisa uma vaga contra os perfis cadastrados e retorna os cinco candidatos com maior aderência.
    """
    try:
        df = pd.read_csv(DATASET_PATH)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=500, detail="Dataset não encontrado.") from exc
    except Exception as exc:  
        raise HTTPException(status_code=500, detail="Erro ao carregar dataset.") from exc

    job_description = (
        "Grau de escolaridade: {escolaridade}\n"
        "Conhecimentos obrigatórios: {obrigatorios}\n"
        "Conhecimentos desejados: {desejados}\n"
        "Tempo de experiência: {experiencia} anos\n"
        "Observações: {observacoes}"
    ).format(
        escolaridade=vaga.escolaridade or "",
        obrigatorios=vaga.obrigatorios or "",
        desejados=vaga.desejados or "",
        experiencia=vaga.experiencia or "",
        observacoes=vaga.observacoes or "",
    )

    resultados = []

    obligatory_knowledge = [
        item.strip().lower()
        for item in re.split(r"[,\n;]", vaga.obrigatorios or "")
        if item.strip()
    ]

    for _, row in df.iterrows():
        if obligatory_knowledge:
            candidate_skills = str(row.get("skills", "")).lower()
            if not any(obligatory in candidate_skills for obligatory in obligatory_knowledge):
                continue

        candidate = {
            "name": row["name"],
            "summary": row.get("summary", ""),
            "experience": row.get("experience", 0),
            "skills": row.get("skills", ""),
            "escolaridade": row.get("escolaridade", ""),
            "about_me": row.get("about_me", ""),
        }

        try:
            res = analyze_profile_with_ollama(job_description, candidate)
        except Exception as exc:  # p
            raise HTTPException(status_code=502, detail="Erro ao consultar o modelo de análise.") from exc

        resultados.append(
            {
                "name": row["name"],
                "score": res.get("aderencia", 0),
                "reason": res.get("justificativa", ""),
                "linkedin": row.get("linkedin_url", ""),
                "about_me": candidate["about_me"],
            }
        )

    top_results = sorted(resultados, key=lambda x: x["score"], reverse=True)[:5]

    return top_results
