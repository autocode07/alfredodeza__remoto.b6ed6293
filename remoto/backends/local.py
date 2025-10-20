from . import BaseConnection
import socket


class LocalConnection(BaseConnection):

    def __init__(self, **kw):
        """TODO: Implement this function"""
        super().__init__(**kw)

    def _make_connection_string(self, hostname, _needs_ssh=None, use_sudo=None):
        """TODO: Implement this function"""
        return "local"
