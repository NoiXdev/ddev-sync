"""Pull user-generated files from the remote with rsync."""

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ddev_sync.operations.base import ExecutionContext, OperationError
from ddev_sync.transport.ssh import rsync_pull_command

# Where preflight leaves the optional remotes it found missing, for the files
# step to skip. Preflight already asked the remote in one round trip, so the
# step asks nothing again.
MISSING_OPTIONAL_CACHE_KEY = "files.missing_optional"


@dataclass(frozen=True)
class FilePair:
    """One remote directory and where it lands locally."""

    remote: str
    local: Path
    delete: bool
    # A directory a project of this kind may or may not have, such as TYPO3's
    # legacy `public/uploads/`: when the remote lacks it, the sync skips it
    # instead of refusing to start.
    optional: bool = False


def validate_path_pairs(context: ExecutionContext) -> list[FilePair]:
    """Resolve and check every configured path pair.

    Called before execution so that a path escaping the project root is caught
    while nothing has moved yet, rather than after rsync has already written
    somewhere it should not have.
    """
    return [_pair(context, entry) for entry in context.config_list("files.paths")]


def _pair(context: ExecutionContext, entry: Mapping[str, Any]) -> FilePair:
    remote = entry.get("remote")
    local = entry.get("local")
    if remote is None:
        raise OperationError(f"a files.paths entry is missing 'remote': {dict(entry)}")
    if local is None:
        raise OperationError(f"a files.paths entry is missing 'local': {dict(entry)}")
    return FilePair(
        remote=context.remote_data(str(remote)),
        local=context.local(str(local)),
        delete=bool(entry.get("delete", False)),
        optional=entry.get("optional") is True,
    )


class FilesRsyncOperation:
    """Pulls one configured directory from the remote."""

    def execute(self, context: ExecutionContext, params: Mapping[str, Any]) -> None:
        """Transfer the directory described by `params`."""
        pair = _pair(context, params)
        if pair.optional and pair.remote in context.cache.get(MISSING_OPTIONAL_CACHE_KEY, ()):
            context.progress(f"skipped {pair.remote}: optional, and the remote does not have it")
            return
        pair.local.mkdir(parents=True, exist_ok=True)
        argv = rsync_pull_command(
            context.target,
            pair.remote,
            f"{pair.local}/",
            delete=pair.delete,
        )
        # `rsync_pull_command` already asks for `--info=progress2`; it went
        # unseen only because the runner captured it. On a terminal, let it
        # through. Only stdout is inherited, so stderr is still captured for
        # the failure message below.
        result = context.runner.run(argv, passthrough=context.stdout_is_terminal)
        if not result.ok:
            raise OperationError(
                f"rsync of {pair.remote} failed (exit {result.returncode}): {result.stderr.strip()}"
            )
