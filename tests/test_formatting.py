# tests/test_formatting.py
"""Testes para streamlit_agent/agent/formatting.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "streamlit_agent"))

from agent.formatting import escape_dollars  # noqa: E402


class TestEscapeDollars:
    def test_two_reais_values_are_escaped(self):
        """Dois "R$" na mesma frase viravam fórmula LaTeX no Streamlit."""
        text = "Win-back (R$ 3,2M em jogo). Meta: R$ 240k em 90 dias."
        assert escape_dollars(text) == r"Win-back (R\$ 3,2M em jogo). Meta: R\$ 240k em 90 dias."

    def test_text_without_dollar_is_unchanged(self):
        assert escape_dollars("Gini 0,48 e 22,9% em risco") == "Gini 0,48 e 22,9% em risco"

    def test_already_escaped_dollar_is_kept(self):
        assert escape_dollars(r"R\$ 10") == r"R\$ 10"

    def test_inline_code_is_untouched(self):
        assert escape_dollars("custo R$ 5 em `$total`") == r"custo R\$ 5 em `$total`"

    def test_code_block_is_untouched(self):
        text = "R$ 1\n```sql\nSELECT '$x'\n```\nR$ 2"
        assert escape_dollars(text) == "R\\$ 1\n```sql\nSELECT '$x'\n```\nR\\$ 2"
