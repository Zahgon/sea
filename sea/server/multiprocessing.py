import contextlib
import glob
import multiprocessing
import os
import signal
import socket
import time
from concurrent import futures
from typing import List

import grpc
from grpc_reflection.v1alpha import reflection

from sea import signals


class Server:

    def __init__(self, app):
        self.app = app
        self.worker_num: int = self.app.config["GRPC_WORKERS"]
        self.thread_num: int = self.app.config.get("GRPC_THREADS")
        self.host: str = self.app.config["GRPC_HOST"]
        self.port: int = self.app.config["GRPC_PORT"]
        self.workers: List[multiprocessing.Process] = []
        self._stopped: bool = False
        self.server: grpc.Server = None

    def _run_server(self, bind_address):
        pass

    def _run_prometheus_http_server(self):
        pass

    def _clean_prometheus(self):
        pass

    def run(self):
        pass

    def _register_signals(self):
        pass

    def _stop_handler(self, signum, frame):
        pass


@contextlib.contextmanager
def _reserve_address_port(host, port):
    pass
