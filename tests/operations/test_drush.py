import json
from pathlib import Path
from typing import Any

import pytest

from ddev_sync.operations.drush import drush_entrypoint, drush_major, resolve_drush
from ddev_sync.operations.placeholders import expand_value
from ddev_sync.operations.sanitize import SanitizeOperation
from ddev_sync.transport.fake import FakeCommandRunner
from tests.operations.test_catalog import make_context, rule_config


def write_lock(root: Path, *, packages: Any = (), dev: Any = ()) -> None:
    lock = {"packages": list(packages), "packages-dev": list(dev)}
    (root / "composer.lock").write_text(json.dumps(lock), encoding="utf-8")


def drush(version: str) -> dict[str, str]:
    return {"name": "drush/drush", "version": version}


@pytest.mark.parametrize(
    ("version", "major"),
    [
        ("13.8.0", 13),
        ("v13.8.0", 13),
        ("15.0.0-rc1", 15),
        ("dev-15.x", 15),
        ("15.x-dev", 15),
        ("dev-main", None),
    ],
)
def test_the_drush_major_comes_from_composer_lock(
    tmp_path: Path, version: str, major: int | None
) -> None:
    write_lock(tmp_path, packages=[{"name": "drupal/core"}, drush(version)])
    assert drush_major(tmp_path) == major


def test_drush_is_also_found_among_dev_packages(tmp_path: Path) -> None:
    write_lock(tmp_path, dev=[drush("15.0.0")])
    assert drush_major(tmp_path) == 15


@pytest.mark.parametrize(
    "content",
    [None, "not json", "[]", json.dumps({"packages": "nope", "packages-dev": [1, "x"]})],
)
def test_an_unreadable_or_drushless_lock_has_no_major(tmp_path: Path, content: str | None) -> None:
    if content is not None:
        (tmp_path / "composer.lock").write_text(content, encoding="utf-8")
    assert drush_major(tmp_path) is None


@pytest.mark.parametrize(
    ("version", "entrypoint"),
    [("13.8.0", "vendor/bin/drush"), ("15.0.0-rc1", "vendor/bin/dr"), ("16.1.0", "vendor/bin/dr")],
)
def test_drush_15_runs_through_dr(tmp_path: Path, version: str, entrypoint: str) -> None:
    write_lock(tmp_path, packages=[drush(version)])
    assert drush_entrypoint(tmp_path) == entrypoint


def test_a_project_without_drush_keeps_the_drush_entrypoint(tmp_path: Path) -> None:
    # Drupal 11.4+ ships `vendor/bin/dr` with drush 13 too; it decides nothing.
    (tmp_path / "vendor" / "bin").mkdir(parents=True)
    (tmp_path / "vendor" / "bin" / "dr").write_text("", encoding="utf-8")
    assert drush_entrypoint(tmp_path) == "vendor/bin/drush"


def test_the_entrypoint_is_read_once_per_run(tmp_path: Path) -> None:
    write_lock(tmp_path, packages=[drush("15.0.0")])
    context = make_context(FakeCommandRunner(), tmp_path)
    assert resolve_drush(context) == "vendor/bin/dr"
    write_lock(tmp_path, packages=[drush("13.8.0")])
    assert resolve_drush(context) == "vendor/bin/dr"


def test_the_drush_placeholder_expands_to_the_entrypoint(tmp_path: Path) -> None:
    write_lock(tmp_path, packages=[drush("15.0.0-rc1")])
    context = make_context(FakeCommandRunner(), tmp_path)
    assert expand_value("${DRUSH} cache:rebuild", context) == "vendor/bin/dr cache:rebuild"


def test_the_drush_admin_driver_uses_dr_for_both_commands(tmp_path: Path) -> None:
    write_lock(tmp_path, packages=[drush("15.0.0-rc1")])
    runner = FakeCommandRunner()
    runner.script_prefix(["docker", "exec"], stdout="created")
    runner.script_prefix(["docker", "exec"], stdout="role added")
    config = rule_config(name="admin", operation="create_admin", driver="drush", user="ddev")
    SanitizeOperation().execute(make_context(runner, tmp_path, **config), {})
    heads = [list(argv[argv.index("ddev-acme-web") + 1 :][:2]) for argv in runner.calls]
    assert heads == [["vendor/bin/dr", "user:create"], ["vendor/bin/dr", "user:role:add"]]
