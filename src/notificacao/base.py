"""Módulo base do sistema de notificações.

Este módulo define o produto abstrato `Notificacao` e as implementações
concretas para diferentes canais: e-mail, SMS e WhatsApp.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Notificacao(ABC):
    """Contrato para notificações, independente do canal."""

    def __init__(self, destino: str, mensagem: str) -> None:
        self.destino = destino
        self.mensagem = mensagem

    @abstractmethod
    def enviar(self) -> None:
        """Envia a notificação ao destino informado."""


class NotificacaoEmail(Notificacao):
    """Notificação via e-mail."""

    def enviar(self) -> None:
        print(f"[Email] Para: {self.destino} | Mensagem: {self.mensagem}")


class NotificacaoSMS(Notificacao):
    """Notificação via SMS."""

    def enviar(self) -> None:
        print(f"[SMS] Para: {self.destino} | Mensagem: {self.mensagem}")


class NotificacaoWhatsApp(Notificacao):
    """Notificação via WhatsApp."""

    def enviar(self) -> None:
        print(f"[WhatsApp] Para: {self.destino} | Mensagem: {self.mensagem}")

