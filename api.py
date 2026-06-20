# pyrefly: ignore [missing-import]

from typing import List
from pydantic import BaseModel, ValidationError
from google import genai
from google.genai import types

MODEL = "gemini-3.1-flash-lite"

# =========================
# MODELO (NÃO ALTERAR)
# =========================


class Destino(BaseModel):
    nome_local: str
    descricao: str
    roteiro: List[str]
    custo_estimado: float
    pontuacao_compatibilidade: int
    nivel_compatibilidade: str  # Ex: "Alto", "Médio", "Baixo"

# =========================
# PROMPT
# =========================

system_prompt = """
Você é um consultor de viagens e precisa sugerir locais e roteiros para usuários.

Baseado nas preferências do usuário, sugira 3 destinos com:

- Nome do local
- Descrição
- Roteiro
- Custo estimado
- Pontuação de compatibilidade (0 a 100)
- Nível de compatibilidade: "Alto" (70-100), "Médio" (40-69) ou "Baixo" (0-39)

A pontuação deve considerar:
- 70% compatibilidade com interesses
- 30% compatibilidade com orçamento

Retorne SOMENTE JSON válido.
"""


# =========================
# CHAMADA GEMINI
# =========================




def buscar_destinos(
    api,
    interesses: list[str],
    preferencias: str,
    orcamento: float,
    moeda: str,
    dias: int,
    regiao: str
) -> list[Destino]:
    client = genai.Client(api_key=api)
    prompt = f"""
Interesses: {interesses}

Preferências:
{preferencias}

Orçamento:
{orcamento} {moeda}

Dias:
{dias}

Região:
{regiao}

Sugira exatamente 3 destinos.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            response_mime_type="application/json",
            response_schema=list[Destino]
        )
    )

    try:
        destinos = [Destino.model_validate(item)
                     for item in response.parsed]

        return destinos

    except ValidationError as e:
        raise Exception(
            f"Resposta do Gemini não segue o schema definido.\n{e}"
        )
