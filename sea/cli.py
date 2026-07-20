import sys
import os
import argparse
import logging
from importlib.metadata import entry_points

from sea.utils import import_string
from sea import create_app


class JobException(RuntimeError):
    pass


class JobOption:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs


class JobManager:
    def __init__(self):
        self._jobs = {}

    def job(
        self, name, inapp=True, env="development", proxy=False, *args, **kwargs
    ):
        def wrapper(func):
            pass

        return wrapper

    def option(self, *args, **kwargs):
        def wrapper(func):
            pass

        return wrapper

    @property
    def jobs(self):
        pass


jobm = JobManager()


def _load_jobs():
    pass


def _build_parser(subparsers):
    pass


def _run(root):
    pass


def main():
    pass
