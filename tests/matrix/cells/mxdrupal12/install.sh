# A real Drupal 12, with its schema created by its own installer - including
# users_field_data, the table profiles/drupal.yaml declares. drush comes from
# the project's dependencies. Drush 15 has no `drush` entrypoint of its own:
# its commands run through Drupal's `vendor/bin/dr`, which is what the
# profile's `${DRUSH}` resolves to here, and `site:install` / `pm:install`
# are `install` / `ex:install` there.
#
# Pinned to the major, as `mxdrupal11` is to 11: each cell states one
# version, and the newest stable moving on must not move a cell with it.
# Drupal 12 needs PHP 8.5, which is why this cell runs on php:8.5-cli.
composer create-project --no-interaction --prefer-dist "drupal/recommended-project:^12" .
# No stable drush installs beside Drupal 12 yet: 13.8 still wants Symfony 7
# and Guzzle 7, while Drupal 12 brings Symfony 8 and Guzzle 8. Drush 15 is
# the line for Drupal 12, and 15.0.0-rc1 is its only release so far, so the
# cell takes that release candidate by name. Its code generator dependency is
# `^3.6 || ^4@dev`, and only the 4.x branch, unreleased, accepts Symfony 8; a
# dependency's `@dev` lets nothing in, so the project root has to ask for that
# branch itself. Move both to stable constraints once they are released.
composer require --no-interaction \
  "drush/drush:15.0.0-rc1" "chi-teck/drupal-code-generator:4.x-dev"

vendor/bin/dr install standard \
  --db-url=mysql://db:db@ddev-mxdrupal12-db:3306/db \
  --site-name=matrix \
  --account-name=installer \
  --account-pass=Password.1234 \
  --no-interaction

# A database update that exists in the project but has run nowhere, as it would
# on a branch ahead of production. The module is installed first with only an
# update 10000, so Drupal records the schema version 10000 for it; update
# 10001 is added to the code afterwards. The dump taken from the local database
# therefore carries version 10000 and lacks the table the update creates, and
# the only thing that can bring it into existence after the sync is the
# profile's own `${DRUSH} updatedb` - which is `allow_failure`, so its effect
# is the only evidence it ran.
mkdir -p web/modules/custom/matrix_marker
cat > web/modules/custom/matrix_marker/matrix_marker.info.yml <<'YML'
name: Matrix marker
type: module
description: Carries one pending database update for the verification matrix.
core_version_requirement: ^11 || ^12
YML
cat > web/modules/custom/matrix_marker/matrix_marker.install <<'PHP'
<?php

/**
 * Already applied: the version this module is installed at.
 */
function matrix_marker_update_10000() {
}
PHP
vendor/bin/dr ex:install matrix_marker --no-interaction
cat >> web/modules/custom/matrix_marker/matrix_marker.install <<'PHP'

/**
 * Not applied anywhere yet: creates the table the matrix looks for.
 */
function matrix_marker_update_10001() {
  \Drupal::database()->schema()->createTable('matrix_marker', [
    'fields' => ['id' => ['type' => 'int', 'not null' => TRUE]],
    'primary key' => ['id'],
  ]);
}
PHP

# Printed last, because conftest shows the tail of the output: these lines are
# the whole environment (PHP, composer, framework) the row in VERIFIED.md will
# claim to have been verified against.
composer show drupal/core | grep -E '^(name|versions) '
composer show drush/drush | grep -E '^versions '
php -v | head -1
composer --version
