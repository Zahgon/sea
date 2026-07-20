import os

from sea import current_app
from sea.cli import JobException, jobm


@jobm.job("server", aliases=["s"], help="Run Server")
@jobm.option(
    "-M",
    "--worker_mode",
    required=False,
    action="store",
    help="Worker mode. threading|multiprocessing",
)
def server(worker_mode):
    pass


@jobm.job("console", aliases=["c"], help="Run Console")
def console():
    pass


@jobm.job("generate", aliases=["g"], inapp=False, help="Generate RPC")
@jobm.option(
    "-I",
    "--proto_path",
    required=True,
    action="append",
    help="the dir in which we'll search the proto files",
)
@jobm.option(
    "protos",
    nargs="+",
    help="the proto files which will be compiled."
    'the paths are related to the path defined in "-I"',
)
def generate(proto_path, protos):
    pass


@jobm.job("test", env="testing", inapp=False, proxy=True, help="run test")
def runtest(argv):
    pass


@jobm.job("new", aliases=["n"], inapp=False, help="Create Sea Project")
@jobm.option("project", help="project name")
@jobm.option(
    "--skip-git", action="store_true", help="skip add git files and run git init"
)
@jobm.option("--skip-peewee", action="store_true", help="skip peewee")
@jobm.option("--skip-cache", action="store_true", help="skip cache")
@jobm.option("--skip-async-task", action="store_true", help="skip async_task")
@jobm.option("--skip-bus", action="store_true", help="skip bus")
@jobm.option("--skip-sentry", action="store_true", help="skip sentry")
def new(project, **extra):
    pass
