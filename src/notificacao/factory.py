"""Simple Factory para o sistema de notificações.

`NotificacaoFactory` centraliza decisões de criação dos produtos concretos
com base em parâmetros como canal e urgência.
"""

from __future__ import annotations

from .base import Notificacao, NotificacaoEmail, NotificacaoSMS, NotificacaoWhatsApp


class NotificacaoFactory:
    """Fábrica simples que cria notificações conforme a necessidade do cliente."""

    @staticmethod
    def criar(destino: str, mensagem: str, canal: str | None = None, urgente: bool = False) -> Notificacao:
        """Cria uma notificação apropriada.

        Regras:
        - Se `canal` for especificado, usa o canal solicitado.
        - Caso contrário, se `urgente` for verdadeiro, prioriza SMS.
        - Na ausência de ambos, utiliza e-mail.
        """
        if canal:
            c = canal.strip().lower()
            if c == "email":
                return NotificacaoEmail(destino, mensagem)
            if c == "sms":
                return NotificacaoSMS(destino, mensagem)
            if c in ("whatsapp", "zap"):
                return NotificacaoWhatsApp(destino, mensagem)
            raise ValueError(f"Canal de notificação não suportado: {canal}")

        if urgente:
            return NotificacaoSMS(destino, mensagem)

        return NotificacaoEmail(destino, mensagem)

