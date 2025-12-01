"""Cliente/serviço que usa `NotificacaoFactory` para enviar mensagens.

O cliente permanece desacoplado dos tipos concretos graças à fábrica.
"""

from __future__ import annotations

from .factory import NotificacaoFactory


def enviar_notificacao(destino: str, mensagem: str, canal: str | None = None, urgente: bool = False):
    """Cria e envia uma notificação por meio da Simple Factory."""
    notif = NotificacaoFactory.criar(destino=destino, mensagem=mensagem, canal=canal, urgente=urgente)
    notif.enviar()
    return notif

