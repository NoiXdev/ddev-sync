"""Which executable runs drush's commands in this project.

Drush 15 removed its own `drush` entrypoint: its commands now run through
Drupal core's `dr` (Doctor, Drupal 11.4+), and `vendor/bin/drush` only prints
"Instead of calling drush, call dr." (https://weitzman.github.io/blog/drush-15).
The commands this project calls - `cache:rebuild`, `updatedb`, `user:create`,
`user:role:add` - keep their names and options there.

The presence of `vendor/bin/dr` decides nothing: Drupal 11.4+ ships it next
to drush 13 as well, where `vendor/bin/drush` is still the one that knows
drush's commands. What decides is the drush version the project installs,
read from its committed `composer.lock`, which is there before
`composer install` has run.
"""

import json
import re
from pathlib import Path
from typing import Any

from ddev_sync.operations.base import ExecutionContext

DRUSH_PLACEHOLDER = "${DRUSH}"
DRUSH_ENTRYPOINT = "vendor/bin/drush"
DOCTOR_ENTRYPOINT = "vendor/bin/dr"
_FIRST_DOCTOR_MAJOR = 15
_CACHE_KEY = "drush.entrypoint"

# Composer writes a tagged release as "15.0.0-rc1" or "v13.8.0" and a branch
# as "dev-15.x" or "15.x-dev"; the major is the leading number in each.
_MAJOR = re.compile(r"(?:dev-)?v?(\d+)")


def drush_major(root: Path) -> int | None:
    """The major version of `drush/drush` in `root`'s composer.lock, if any.

    `None` when there is no lock file, it is not JSON, it does not list
    drush, or the version has no leading number (a branch like "dev-main").
    """
    try:
        lock = json.loads((root / "composer.lock").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(lock, dict):
        return None
    for section in ("packages", "packages-dev"):
        for package in _packages(lock.get(section)):
            if package.get("name") == "drush/drush":
                match = _MAJOR.match(str(package.get("version", "")))
                return int(match.group(1)) if match else None
    return None


def _packages(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        return []
    return [package for package in value if isinstance(package, dict)]


def drush_entrypoint(root: Path) -> str:
    """`vendor/bin/dr` for drush 15 and later, `vendor/bin/drush` otherwise.

    Anything not recognisably drush 15+ - including no drush at all - keeps
    `vendor/bin/drush`, which is what every earlier release of this project
    called.
    """
    major = drush_major(root)
    if major is not None and major >= _FIRST_DOCTOR_MAJOR:
        return DOCTOR_ENTRYPOINT
    return DRUSH_ENTRYPOINT


def resolve_drush(context: ExecutionContext) -> str:
    """`drush_entrypoint` for the local project, read once per sync run."""
    cache = context.cache
    if _CACHE_KEY not in cache:
        cache[_CACHE_KEY] = drush_entrypoint(context.project.root)
    return str(cache[_CACHE_KEY])
