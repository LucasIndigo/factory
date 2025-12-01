"""Módulo base do sistema de pagamento.

Define a hierarquia de produtos do padrão Factory Method:
- `Pagamento` é o produto abstrato.
- `PagamentoCartao`, `PagamentoBoleto` e `PagamentoPix` são produtos concretos.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Pagamento(ABC):
    """Contrato comum para diferentes meios de pagamento.

    Cada implementação deve definir como processar o pagamento via `pagar`.
    """

    @abstractmethod
    def pagar(self, valor: float) -> None:
        """Processa o pagamento do valor informado."""


class PagamentoCartao(Pagamento):
    """Pagamento via cartão de crédito ou débito."""

    def __init__(self, numero_cartao: str | None = None, titular: str | None = None) -> None:
        self.numero_cartao = numero_cartao
        self.titular = titular

    def pagar(self, valor: float) -> None:
        print(f"[Cartão] Processando pagamento de R$ {valor:,.2f} para {self.titular or 'titular não informado'}.")


class PagamentoBoleto(Pagamento):
    """Pagamento via boleto bancário."""

    def __init__(self, codigo_barras: str | None = None) -> None:
        self.codigo_barras = codigo_barras or "00000000000000000000000000000000000000000000"

    def pagar(self, valor: float) -> None:
        print(f"[Boleto] Gerando boleto de R$ {valor:,.2f} - código: {self.codigo_barras}.")


class PagamentoPix(Pagamento):
    """Pagamento via PIX."""

    def __init__(self, chave_pix: str) -> None:
        self.chave_pix = chave_pix

    def pagar(self, valor: float) -> None:
        print(f"[PIX] Enviando R$ {valor:,.2f} para chave {self.chave_pix}.")

