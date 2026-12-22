"""Ajustes de texto antes de exibir respostas do agente no Streamlit."""

import re

# Trechos de código (blocos ``` e `inline`) ficam como estão: lá dentro o "$" não vira fórmula.
_CODE = re.compile(r"(```.*?```|`[^`\n]*`)", re.DOTALL)
# "$" ainda não escapado.
_DOLLAR = re.compile(r"(?<!\\)\$")


def escape_dollars(text: str) -> str:
    """Escapa "$" para o st.markdown não tratar "R$ 3,2M ... R$ 7" como fórmula LaTeX.

    Sem isso, duas ocorrências de "R$" na mesma resposta fazem o trecho entre elas
    ser renderizado em itálico matemático, sem espaços e sem os cifrões.
    """
    parts = _CODE.split(text)
    return "".join(p if i % 2 else _DOLLAR.sub(r"\\$", p) for i, p in enumerate(parts))
