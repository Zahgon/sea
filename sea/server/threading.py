import signal
import time
from concurrent import futures

import grpc
from grpc_reflection.v1alpha import reflection

from sea import signals


class Server:

    def __init__(self, app):
        self.app = app
        self.workers = self.app.config["GRPC_WORKERS"]
        self.host = self.app.config["GRPC_HOST"]
        self.port = self.app.config["GRPC_PORT"]
        self.server = grpc.server(futures.ThreadPoolExecutor(max_workers=self.workers))
        self.server.add_insecure_port("{}:{}".format(self.host, self.port))
        self._stopped = False

    def run(self):
        pass

    def register_signal(self):
        pass

    def _stop_handler(self, signum, frame):
        pass
