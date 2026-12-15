## [0.1.0-rc.10](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.9...v0.1.0-rc.10) (2026-12-15)


### Features

* **drupal:** call drush 15 through Drupal's dr entrypoint ([b22a6c9](https://github.com/NoiXdev/ddev-sync/commit/b22a6c9a2fca87b9813e5f83ba0b72f477a8914f))

## [0.1.0-rc.9](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.8...v0.1.0-rc.9) (2026-12-10)


### Features

* **files:** skip a files path marked optional that the remote does not have ([88dde9d](https://github.com/NoiXdev/ddev-sync/commit/88dde9dcb27944beed2ad091f2482e4fd7b5f467))

## [0.1.0-rc.8](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.7...v0.1.0-rc.8) (2026-11-24)


### Bug Fixes

* **image:** pin the mariadb-client Alpine now carries ([0a294d6](https://github.com/NoiXdev/ddev-sync/commit/0a294d61eee5e719f1af19ce8253cd2e50798b9c))
* **image:** pin the openssh, rsync and docker-cli Alpine now carries ([f7876bc](https://github.com/NoiXdev/ddev-sync/commit/f7876bc3b9da3eceac6ea71052d7b76e03c3a7b1))
* **ssh:** use the agent socket that answers and offer one key per target ([2c169bc](https://github.com/NoiXdev/ddev-sync/commit/2c169bc5ac5fd7e0226c1f965aa8c68cf538ef92))

## [0.1.0-rc.7](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.6...v0.1.0-rc.7) (2026-11-05)


### Features

* **cli:** configure which steps the picker ticks and offer to save changes ([8a628df](https://github.com/NoiXdev/ddev-sync/commit/8a628df36aea94b81fa1f138edfd22a0bc4e58d9))
* **cli:** open a shell on a target's host with ddev sync ssh ([92fd2e6](https://github.com/NoiXdev/ddev-sync/commit/92fd2e6f0474d5a1c6dbad2e654b9a0f1302c8a4))
* **env:** pull profile defaults, extend them, or pull everything ([e2fce28](https://github.com/NoiXdev/ddev-sync/commit/e2fce2853d74c1732d835364c5b245f54c315be6))


### Bug Fixes

* **image:** pin the rclone Alpine now carries ([fe953b0](https://github.com/NoiXdev/ddev-sync/commit/fe953b0b1fe7c77e2f1f2daeffee1bf73bd6bdbc))

## [0.1.0-rc.6](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.5...v0.1.0-rc.6) (2026-11-05)


### Features

* **endpoint:** hand over the whole environment with DDEV_SYNC_EXPORT_ENV: all ([1703176](https://github.com/NoiXdev/ddev-sync/commit/1703176bca330d3261764dc3905c25c8464b8def))
* **env:** copy the values env.pull names into the local env file ([7a2cbcd](https://github.com/NoiXdev/ddev-sync/commit/7a2cbcdbe7e3d31c5e1dd945d0e1f599e70e586c))
* **env:** read and check the values env.pull names before anything moves ([ffdb6ca](https://github.com/NoiXdev/ddev-sync/commit/ffdb6cab4a94bf67b212583e24033848baabf58a))


### Bug Fixes

* **config:** keep what a bad env.pull holds out of its error ([ee100b7](https://github.com/NoiXdev/ddev-sync/commit/ee100b71a4abdec24b48e1529b7429acc62f5db0))
* **database:** name the line break when the endpoint skipped a credential ([c5172d7](https://github.com/NoiXdev/ddev-sync/commit/c5172d7ed5867b1c2553c24767c1115e43f0a5bb))
* **endpoint:** read an environment entry past busybox's default command line ([0cda23e](https://github.com/NoiXdev/ddev-sync/commit/0cda23ea8b5f8071af8dd4f3a80646c058b6d6b4))
* **env:** encode and read single quotes as phpdotenv really does ([b07932b](https://github.com/NoiXdev/ddev-sync/commit/b07932beb81ae069656cd9365c6784a407e78c88))
* **env:** keep pulled values out of a tracked later env file ([f990d0f](https://github.com/NoiXdev/ddev-sync/commit/f990d0f86e5b838e2aa79b3ad107798b509d9a12))
* **env:** mask a pulled value appended behind a quote never closed ([e5290df](https://github.com/NoiXdev/ddev-sync/commit/e5290dfe40e0ce77fe6725fd52f986ad27b252b4))
* **env:** replace a multi-line local value whole and print env.pull notices ([d85ba78](https://github.com/NoiXdev/ddev-sync/commit/d85ba789a002de489322ec1534b0235488ad8714))
* **env:** write a handover value holding =" in double quotes ([fbf071d](https://github.com/NoiXdev/ddev-sync/commit/fbf071ddd8e6325295e4f8b1823905d87cd1c1d6))
* **preflight:** refuse a files path the remote does not have ([d867c0e](https://github.com/NoiXdev/ddev-sync/commit/d867c0efbed572da21fb243c5ad59dccd1b89c28))

## [0.1.0-rc.5](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.4...v0.1.0-rc.5) (2026-10-30)


### Features

* **cli:** end every error with a link to its docs entry ([3d73561](https://github.com/NoiXdev/ddev-sync/commit/3d73561bfea2163b523a4ebb1dad34556e845a90))
* **database:** read credentials an endpoint hands over from its environment ([0e7dfb3](https://github.com/NoiXdev/ddev-sync/commit/0e7dfb3ea594ebb42965883366c0e8d75fd7e669))
* **endpoint:** hand listed environment variables to the sync session ([98b28ef](https://github.com/NoiXdev/ddev-sync/commit/98b28ef2d366875c2a6ea57600aba25fc603f793))
* **init:** point a docker target without an env file at the handover ([8d8b8f1](https://github.com/NoiXdev/ddev-sync/commit/8d8b8f1ca37edd806d31d748cc466296c562b2ac))
* link the most common errors to their own docs entry ([dd8e3ba](https://github.com/NoiXdev/ddev-sync/commit/dd8e3ba9cee6ac8e817483e28661c90403ae3fd5))


### Bug Fixes

* **cli:** give a helper's error the area of the code that called it ([5903e49](https://github.com/NoiXdev/ddev-sync/commit/5903e49786a43e3ae9b9d8a46633eabc27751ae8))
* **database:** join every env file but the handover onto the data root ([b92349e](https://github.com/NoiXdev/ddev-sync/commit/b92349e507d7a4107dec9d685d8e53216e32f403))
* **endpoint:** find listed variables in a large environment and quote nothing from a list with an = ([499c0e0](https://github.com/NoiXdev/ddev-sync/commit/499c0e0f98134c3b10c78617bc4ca94d07eaf937))
* **endpoint:** keep a mistyped export list out of the log and read only the environment ([8ba210a](https://github.com/NoiXdev/ddev-sync/commit/8ba210af151864bf6e72f25cee65fe1fe297084f))
* give certificate failures their hint wherever the remote is queried ([b510ac7](https://github.com/NoiXdev/ddev-sync/commit/b510ac7baf9739e3311305dca4d7f73923f0ad9e))
* keep the specific credentials link through preflight ([ecfd908](https://github.com/NoiXdev/ddev-sync/commit/ecfd9088debe518a0e4d11f3adabab6af3f6c9ee))

## [0.1.0-rc.4](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.3...v0.1.0-rc.4) (2026-10-27)


### Features

* **cli:** show what a run is waiting on before the first question ([10492ce](https://github.com/NoiXdev/ddev-sync/commit/10492ced569511822db62ed4d5d426008cac913f))
* **cli:** warn when sanitize rules are switched off ([b8e0191](https://github.com/NoiXdev/ddev-sync/commit/b8e0191996348037fab8b6c492cd101cd72a6746))
* **database:** let a project skip the remote TLS certificate check ([405cc1c](https://github.com/NoiXdev/ddev-sync/commit/405cc1c73b88a5a3bf5a555127fd0fa0315416b0))
* **preflight:** check the columns a fake rule names ([853af65](https://github.com/NoiXdev/ddev-sync/commit/853af65813d861a4034f530dd20d8ef7b88aed63))
* **profiles:** fake the users instead of blanking them ([655871e](https://github.com/NoiXdev/ddev-sync/commit/655871e55e4ee019843dae04f83bc553fc943ef1))
* **sanitize:** add the fake operation ([ec15200](https://github.com/NoiXdev/ddev-sync/commit/ec15200e573e3f4245dc5bfa153f9b561c536b7a))
* **sanitize:** generate stable fake values as SQL expressions ([c6b0eca](https://github.com/NoiXdev/ddev-sync/commit/c6b0eca201aa4ec7460d1dc7a3d62108eda3e711))
* **sanitize:** let a project switch off personal-data rules or all of them ([b408924](https://github.com/NoiXdev/ddev-sync/commit/b40892466fe8a2bf3d42d04ee3a9ba885328135b))
* **sanitize:** mark the rules that hide personal data ([cf9b10c](https://github.com/NoiXdev/ddev-sync/commit/cf9b10c3846bb98d04a15d27064f4538b9af71cb))


### Bug Fixes

* **cli:** refuse a malformed sanitize switch on dry-run too ([2c8bd0f](https://github.com/NoiXdev/ddev-sync/commit/2c8bd0f929c99339b3752a8edb9a73903b07b474))
* **preflight:** match column names case-insensitively ([c1321b4](https://github.com/NoiXdev/ddev-sync/commit/c1321b444fdd4f8f5fd93421d200c48514a88c5b))
* **profiles:** fake only the email in the laravel profile ([a5435a9](https://github.com/NoiXdev/ddev-sync/commit/a5435a955c4782dc468ddea66671012f2ef10942))
* **sanitize:** refuse a malformed disable_seeding before the dump ([5afee7e](https://github.com/NoiXdev/ddev-sync/commit/5afee7e58fbbfcee88ac1a1b87e61d7338317add))

## [0.1.0-rc.3](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.2...v0.1.0-rc.3) (2026-10-25)


### Bug Fixes

* **init:** offer composer install when Deployer is required but missing ([69c9d8b](https://github.com/NoiXdev/ddev-sync/commit/69c9d8b0a65efc8cc0cf540da61ac45b7f43738d))
* **ssh:** never prompt, and give the jump host the same options ([b4b3dc5](https://github.com/NoiXdev/ddev-sync/commit/b4b3dc52c0a5a64abafe80cd5dfd8c36691dd9f0))
* **ssh:** share one connection per target for the whole run ([ba7bf1a](https://github.com/NoiXdev/ddev-sync/commit/ba7bf1a44981945dbddfaec73c4fc5c521bb0965))

## [0.1.0-rc.2](https://github.com/NoiXdev/ddev-sync/compare/v0.1.0-rc.1...v0.1.0-rc.2) (2026-10-17)


### Features

* **cli:** say which remote round trip preflight is waiting for ([77e73c9](https://github.com/NoiXdev/ddev-sync/commit/77e73c99860ff1838d1aed1f1aabe4956cb7ea1e))
* **config:** refuse the docker combinations that cannot work ([70181f0](https://github.com/NoiXdev/ddev-sync/commit/70181f0bcb4e1702ce77ba30f5cf24bd694aa699))
* **config:** resolve a docker target into the jump-host shape ([0558ce8](https://github.com/NoiXdev/ddev-sync/commit/0558ce89e0648c91c0aaaada5c31536c101a5e33))
* **endpoint:** a compose template that publishes only on loopback ([e6391fc](https://github.com/NoiXdev/ddev-sync/commit/e6391fc4d74ded148d33ac982d047611cc0fce15))
* **endpoint:** an sshd that carries only what the engine invokes ([cad5040](https://github.com/NoiXdev/ddev-sync/commit/cad5040bf2f29f7ae1fcf5e6b06595c578566a11))
* **preflight:** tell a missing path from an unreadable one ([3cb1b47](https://github.com/NoiXdev/ddev-sync/commit/3cb1b4782f4139d15aafe9f0c61d0c9e4179c1df))


### Bug Fixes

* close the findings of the whole-branch review ([89a3925](https://github.com/NoiXdev/ddev-sync/commit/89a392514c735be5da040411d65595388d17f07c))
* close the findings of the whole-branch review ([c97addb](https://github.com/NoiXdev/ddev-sync/commit/c97addbf11f2220a40bc7b92238fd559f0232a3f))

## [0.1.0-rc.1](https://github.com/NoiXdev/ddev-sync/compare/d7834dcacc517a21df87d36bf0292b615004599d...v0.1.0-rc.1) (2026-10-13)


### Features

* **addon:** add the `ddev sync` command ([a396eab](https://github.com/NoiXdev/ddev-sync/commit/a396eab6946da9e53cbafcf0f20e16a08e36efe6))
* **addon:** install the configuration template as a DDEV add-on ([da1cbb1](https://github.com/NoiXdev/ddev-sync/commit/da1cbb11ffc7c5ffa3f9763dc47d3f68443450ae))
* **addon:** run the engine as a sidecar beside the project ([80a18e1](https://github.com/NoiXdev/ddev-sync/commit/80a18e132c555b0381689120f14793227d46d733))
* **cli:** add --features, --no-features, --feature-root and build ([53473bf](https://github.com/NoiXdev/ddev-sync/commit/53473bfe7c713204ed6e11d3e46d51d717accf5b))
* **cli:** add -v, -vv and -vvv ([0b1e1a3](https://github.com/NoiXdev/ddev-sync/commit/0b1e1a3268997cf3dc3bb1d848d91787d1c18ede))
* **cli:** add `ddev sync init` ([0cec2d2](https://github.com/NoiXdev/ddev-sync/commit/0cec2d22ca419bb24b26f25ffcd044b1f2a6c283))
* **cli:** add a colour helper and the rule for when to use it ([ece8f8a](https://github.com/NoiXdev/ddev-sync/commit/ece8f8aadb790b8991427af96baf6baa58c6287b))
* **cli:** add live-run reporter and interactive prompts ([e747655](https://github.com/NoiXdev/ddev-sync/commit/e7476558df1937ff7d696dc6b0bbf532a86e0e39))
* **cli:** answer `ddev sync help <command>` ([08a2904](https://github.com/NoiXdev/ddev-sync/commit/08a29049b9f554be8ea5d5046790a81274fe1756))
* **cli:** answer `ddev sync help` ([7c7bfd8](https://github.com/NoiXdev/ddev-sync/commit/7c7bfd889752da45f028e59b23b00e7000d95c8f))
* **cli:** ask `init` for the production URL a sanitize rule needs ([867064e](https://github.com/NoiXdev/ddev-sync/commit/867064e95dcd28f113f8925b7508a0f69cfce474))
* **cli:** ask the questions `init` needs ([315d475](https://github.com/NoiXdev/ddev-sync/commit/315d4750f23acdb543984ca28d809f8832ef7bb3))
* **cli:** describe each step instead of printing its command line ([3300f51](https://github.com/NoiXdev/ddev-sync/commit/3300f51b3b5b36a64b280c760b33b20d152a43d1))
* **cli:** have `init` ask where the credentials file is on the target ([8f9a2b6](https://github.com/NoiXdev/ddev-sync/commit/8f9a2b698ffb3f2d8cf8f60885c6a8a0d8d65bd7))
* **cli:** have `init` find the env file before a sync stops at it ([b7102eb](https://github.com/NoiXdev/ddev-sync/commit/b7102eb5c8eca0b5997ec5ffa462973de3b5655b))
* **cli:** import a target's connection from Deployer ([29e50bd](https://github.com/NoiXdev/ddev-sync/commit/29e50bd02108b2575a6d9ea39cf21f3e50946e48))
* **cli:** let `init` fall back to credentials entered by hand ([a166d83](https://github.com/NoiXdev/ddev-sync/commit/a166d83491034a1dd493f2490a6b040f66da148e))
* **cli:** offer only the steps this project would actually run ([c09db17](https://github.com/NoiXdev/ddev-sync/commit/c09db17d881106c8ae0f212764e2802b90507283))
* **cli:** render plans as plain text with golden snapshot coverage ([7a02537](https://github.com/NoiXdev/ddev-sync/commit/7a02537fb130bea87e56ba53fa425b28a782df6d))
* **cli:** render targets and doctor checklists ([f24ea91](https://github.com/NoiXdev/ddev-sync/commit/f24ea91c2be213638e46e0deb0fcf5caa573fb58))
* **cli:** separate every prompt from the output above it ([53d59a7](https://github.com/NoiXdev/ddev-sync/commit/53d59a7db2b9a853585a4a0815f2dc368f3fbf29))
* **cli:** show `init` the detected features and let one be dropped ([ef2ac8d](https://github.com/NoiXdev/ddev-sync/commit/ef2ac8dfc6bef397a5a16e457e8f14cfee9b2fd5))
* **cli:** show a deployer target as the declaration it is ([0e85935](https://github.com/NoiXdev/ddev-sync/commit/0e85935392dcadb716ef1a1f4459cf5ef4fc5aa0))
* **cli:** wire config, detection, profiles and planning into ddev-sync --dry-run ([d35bcb8](https://github.com/NoiXdev/ddev-sync/commit/d35bcb82d6be4430da8819d19ea2fff35ad3d49c))
* **cli:** wire interactive run, targets and doctor subcommands ([52dbb07](https://github.com/NoiXdev/ddev-sync/commit/52dbb07bd2d63bb14a38aa4f52a697929cc9813c))
* **cli:** wire the feature subsystem into the run context and the plan ([e5758f0](https://github.com/NoiXdev/ddev-sync/commit/e5758f06f1302deaf3659340da9966ef95696a30))
* **config:** accept a `deployer:` block on a target and guard what it owns ([0f71773](https://github.com/NoiXdev/ddev-sync/commit/0f71773044e4c3ebb0e00bc63b119fcaa9c22dd6))
* **config:** add Stage, TargetSpec and ResolvedTarget models ([d7834dc](https://github.com/NoiXdev/ddev-sync/commit/d7834dcacc517a21df87d36bf0292b615004599d))
* **config:** detect framework major version from composer.lock and WordPress ([d299b70](https://github.com/NoiXdev/ddev-sync/commit/d299b70131c84589d317b1d1d95456fc5bec9a12))
* **config:** discover and load the three user config layers ([0e85bee](https://github.com/NoiXdev/ddev-sync/commit/0e85bee6c735d7e058c4214b38232cc0966470e9))
* **config:** make remote layout a property of the target (spec §4.4.1) ([ecbb56f](https://github.com/NoiXdev/ddev-sync/commit/ecbb56f6363bbef080108dc9b7ef7bf9300a1109))
* **config:** merge layers with extend/replace/prepend and provenance tracking ([4cd4f60](https://github.com/NoiXdev/ddev-sync/commit/4cd4f603374a5a75228b5254210eaf6490a81c91))
* **config:** move the local layer where the add-on already ignores it ([c4b62ff](https://github.com/NoiXdev/ddev-sync/commit/c4b62ff22a702111f871266f47386e1c0820519b))
* **config:** name the remote env file apart from the local one ([583bc16](https://github.com/NoiXdev/ddev-sync/commit/583bc16c8ea6cdc4f42f583883e6b978577da147))
* **config:** parse Deployer's resolved configuration into a connection ([fdd1ed4](https://github.com/NoiXdev/ddev-sync/commit/fdd1ed4c5fc0966f8ff29106b9bb8917daf9901a))
* **config:** resolve targets across layers with extends and cycle detection ([6299f22](https://github.com/NoiXdev/ddev-sync/commit/6299f223ea13b2123d14e66678bc7fd5e8179092))
* **config:** resolve the profile name from flag, config or DDEV type ([e0858a6](https://github.com/NoiXdev/ddev-sync/commit/e0858a622cf5c221ee593612dd681df7b5f5abfd))
* **config:** write one target into a layer, and prove it afterwards ([5147116](https://github.com/NoiXdev/ddev-sync/commit/514711626a58adad61c9cbad6e37d2857e6d1aaa))
* **config:** write settings into a layer, and prove no target moved ([0afeccb](https://github.com/NoiXdev/ddev-sync/commit/0afeccb2bbb053aac15785d9665ff508fec20811))
* **ddev:** read project name, type and docroot from .ddev/config.yaml ([ad12f08](https://github.com/NoiXdev/ddev-sync/commit/ad12f081ddf3a2485de91c2cb046cc92126ea8b7))
* **doctor:** colour the OK and FAIL markers ([16e1479](https://github.com/NoiXdev/ddev-sync/commit/16e1479b41f45f3a6846e6e24c2ee31d88933ab8))
* **doctor:** report whether the credentials actually resolve ([a29c59f](https://github.com/NoiXdev/ddev-sync/commit/a29c59f06c843c9b0ae9fcc7b6ee91928ef89e9f))
* **doctor:** say why the ssh connection check failed ([191d758](https://github.com/NoiXdev/ddev-sync/commit/191d75873cce6430216939b28ca4a87ec7c11120))
* **engine:** build ordered sync plans with hooks and provenance ([7872186](https://github.com/NoiXdev/ddev-sync/commit/787218653a7bd0bd56ce5d3ccbb20742cd06946c))
* **engine:** execute plans with progress reporting and guaranteed teardown ([29f9461](https://github.com/NoiXdev/ddev-sync/commit/29f9461a62dc410ee2edd6c726eb392baad14bfd))
* **engine:** thread params through the plan and harden hook resolution ([3181eb7](https://github.com/NoiXdev/ddev-sync/commit/3181eb7d10546bcfe8afe7fc92dff08d63de49ad))
* **env:** let a profile declare values a project may keep ([973e77f](https://github.com/NoiXdev/ddev-sync/commit/973e77f67be136674857aa64da761d8c413b4c0c))
* **features:** add the closed detection vocabulary ([eb0709f](https://github.com/NoiXdev/ddev-sync/commit/eb0709fc6fca2d7cc3697d1913be75b2807006a1))
* **features:** add the feature schema and registry ([ba84720](https://github.com/NoiXdev/ddev-sync/commit/ba8472049b941d4993e78f9c5f2a7aae44cd64d6))
* **features:** derive the package manager from the lockfile ([bb4cb61](https://github.com/NoiXdev/ddev-sync/commit/bb4cb611c386ba9161cc5cb5ea7ce199fa93af6d))
* **features:** parse the features key and resolve settings ([140a64e](https://github.com/NoiXdev/ddev-sync/commit/140a64e63be81516608e224d34ab5a8445593134))
* **features:** resolve the active feature set into merge layers ([e80f33a](https://github.com/NoiXdev/ddev-sync/commit/e80f33a3e49288820e4c1516e42c92156b77aefc))
* **features:** ship the Laravel feature family ([e03c320](https://github.com/NoiXdev/ddev-sync/commit/e03c3208123781cce6a8c1744287e35e49cde71d))
* **features:** ship the TYPO3 and Symfony stale-derived-state features ([9836e88](https://github.com/NoiXdev/ddev-sync/commit/9836e8836089225ac1178118bf74d86ff106bf9b))
* **files:** let rsync's progress reach the terminal ([c402083](https://github.com/NoiXdev/ddev-sync/commit/c40208346cd6d76ea362c582fcf2063a65eec713))
* **operations:** add execution context with project-root path guarding ([9b46338](https://github.com/NoiXdev/ddev-sync/commit/9b4633832a9b6e61bba21c0b3582df4a27be8c38))
* **operations:** add preflight checks for ssh, deploy path and disk space ([5fcffd5](https://github.com/NoiXdev/ddev-sync/commit/5fcffd5a097bf63f66732306fdc383579b12104c))
* **operations:** add the closed sanitize operation catalog ([f21cddd](https://github.com/NoiXdev/ddev-sync/commit/f21cddd2bb615fa9ffac18ddb5777ef8aa0054e5))
* **operations:** add the sanitize rule engine with SQL and operation rules ([d9d1469](https://github.com/NoiXdev/ddev-sync/commit/d9d14695d81f390a3442b1f7e8e8549c60f1bd4c))
* **operations:** import dumps into the local DDEV database with DEFINER stripping ([eb88624](https://github.com/NoiXdev/ddev-sync/commit/eb88624317fd8c90879692724a047afc16771466))
* **operations:** mirror S3 buckets with rclone, credentials via environment ([94c18c1](https://github.com/NoiXdev/ddev-sync/commit/94c18c173524102b08a43ea3a7343a48962008c4))
* **operations:** pull files with rsync, rejecting paths outside the project ([0ad7b3d](https://github.com/NoiXdev/ddev-sync/commit/0ad7b3d51e365af83e2f8a48bcb364814e2bc960))
* **operations:** rewrite env files in place with a confirmation diff ([7359df1](https://github.com/NoiXdev/ddev-sync/commit/7359df173207cca9a246f964ef9c8fd3734bd164))
* **operations:** run setup commands and hooks through one shared path ([9f02962](https://github.com/NoiXdev/ddev-sync/commit/9f02962691f710cf95896a680b0e7abf3d66ebea))
* **operations:** stream remote database dumps with completeness verification ([75dd5f3](https://github.com/NoiXdev/ddev-sync/commit/75dd5f3d29171ef822e1f932726e7e2a4e636cda))
* **plan:** label setup steps and hooks as running in the web container ([215a503](https://github.com/NoiXdev/ddev-sync/commit/215a503cfbc3310d8c6d05ecc72712d4b7d1de87))
* **plan:** say which env keys the dry-run will empty ([fb552e9](https://github.com/NoiXdev/ddev-sync/commit/fb552e97e2721522b98319c2730fb9e2250aaca0))
* **preflight:** let doctor predict an unreachable web container and a dead agent ([0d8e8ac](https://github.com/NoiXdev/ddev-sync/commit/0d8e8ac0427cf8a453ab6a81b48f07e34b5f79ff))
* **preflight:** let doctor report the sanitize-table probe ([d90a070](https://github.com/NoiXdev/ddev-sync/commit/d90a0700150dc1a2d66e8e18fc4b681bc9252edd))
* **preflight:** probe the remote database for required sanitize tables ([7b323e1](https://github.com/NoiXdev/ddev-sync/commit/7b323e1d5f627141491580f1c467221227d1d629))
* **profiles:** add Shopware 6 and Drupal, replacing hardcoded special cases ([7d6181b](https://github.com/NoiXdev/ddev-sync/commit/7d6181b176cf9175b39ebc4b6da290589ed9d667))
* **profiles:** add the Laravel and Symfony profiles ([80988ed](https://github.com/NoiXdev/ddev-sync/commit/80988ed852d47b6628666c9a3845d37e74bcce7c))
* **profiles:** add the TYPO3 profile family ([a177dbe](https://github.com/NoiXdev/ddev-sync/commit/a177dbe7217f8392428733e6e13d7048f13c8fa0))
* **profiles:** add WordPress with wp-cli credentials and search-replace ([a804f42](https://github.com/NoiXdev/ddev-sync/commit/a804f425f6224324025e4c6f5a5f95b021999d6b))
* **profiles:** reject an env.default that cannot work ([2211289](https://github.com/NoiXdev/ddev-sync/commit/221128938ac11bdf07c8852ced7b8b0699863d22))
* **profiles:** resolve profiles with version variants and nearest-lower fallback ([6c83040](https://github.com/NoiXdev/ddev-sync/commit/6c830406e9d656ecbd619e123eb3b69ad0c60caf))
* **profiles:** stop imposing laravel's queue, cache and session drivers ([03b0ef6](https://github.com/NoiXdev/ddev-sync/commit/03b0ef68cd4e3487c06c6b80216c2a1e7bf382c2))
* **profiles:** truncate TYPO3 scheduler state in the base profile ([e36be62](https://github.com/NoiXdev/ddev-sync/commit/e36be62d2db29f30d2fe84be26e8712aed47ce70))
* **profiles:** validate merged profiles against a schema ([e419934](https://github.com/NoiXdev/ddev-sync/commit/e4199340fd86cb7df67f99922f3b1f0654bfe0e4))
* **registry:** fall back to the repo's own profiles/features in a dev checkout ([50fffc8](https://github.com/NoiXdev/ddev-sync/commit/50fffc85a9ee3556d44d400a5589d9b6cabebef4))
* **symfony:** make the user table name overridable ([0beb970](https://github.com/NoiXdev/ddev-sync/commit/0beb970d02e0d6cf456cec6d05590d460033f483))
* **tools:** turn a green matrix cell into a VERIFIED.md row ([52a876e](https://github.com/NoiXdev/ddev-sync/commit/52a876ecc27a49827d921b87030b8cf4163f8c7d))
* **tools:** write one version into every file that names one ([b508bde](https://github.com/NoiXdev/ddev-sync/commit/b508bdea772704d25de6765bc80c38e1e1ab08d7))
* **transport:** add CommandRunner port with real and fake implementations ([d11d2cc](https://github.com/NoiXdev/ddev-sync/commit/d11d2ccb412e0c60a019daf18cc2a9bed44f0a39))
* **transport:** build ssh, scp and rsync argument vectors with jump host support ([8940abc](https://github.com/NoiXdev/ddev-sync/commit/8940abce8a5f25a6f09aa156345a6097843956d7))
* **transport:** build the argv that runs a command in the web container ([4a164da](https://github.com/NoiXdev/ddev-sync/commit/4a164da4a10e7fdcd8b5de4f4f5a45235237aa5d))
* **transport:** resolve a deployer target by asking the project's Deployer ([2de204a](https://github.com/NoiXdev/ddev-sync/commit/2de204ad98e4dedb6279a9a107134b5aa4f4dd6e))
* **transport:** trust unknown ssh hosts on first use and bound the connect time ([e2a9cf7](https://github.com/NoiXdev/ddev-sync/commit/e2a9cf7117b1a6614eacb5bfa445dfedeb3307cf))


### Bug Fixes

* **addon:** discover the per-machine sidecar facts at every start ([df0f6b2](https://github.com/NoiXdev/ddev-sync/commit/df0f6b284fad3861899195a6e288748deea2524f))
* **addon:** keep the machine-specific lines out of git ([730aa96](https://github.com/NoiXdev/ddev-sync/commit/730aa9650dd06ab3bf17b1b65d38498e38070910))
* **addon:** keep the sidecar's home across restarts and make the hook say what to do ([042bc54](https://github.com/NoiXdev/ddev-sync/commit/042bc54ceb41dac2118f1394b096d03f74e2b663))
* **addon:** make the hook's messages and the compose file's comments exact ([ac6a721](https://github.com/NoiXdev/ddev-sync/commit/ac6a72130c8bf553df033472c286a8cd4165690b))
* **addon:** make the installed template text accurate and the copy atomic ([3a79bc0](https://github.com/NoiXdev/ddev-sync/commit/3a79bc05db4744aed8bf1bc97a36e30890da1ecc))
* **addon:** mount .ddev where DDEV looks for a service's commands ([61f7d9a](https://github.com/NoiXdev/ddev-sync/commit/61f7d9aec901045438de93c85071a46b4e8c008c))
* **addon:** mount the engine's global configuration layer into the sidecar ([d8d9d8d](https://github.com/NoiXdev/ddev-sync/commit/d8d9d8de552ef9bc535455c9f99c2868ecf88c94))
* **addon:** narrow the declared DDEV floor to v1.25.0 ([42ef84d](https://github.com/NoiXdev/ddev-sync/commit/42ef84dd1cecff00ce53cbc7259317c5a36d71a1))
* **addon:** print every step the project needs before it will start ([6be4a6a](https://github.com/NoiXdev/ddev-sync/commit/6be4a6a584c55dbd10c85fcd19abe9e1e790ab8c))
* **addon:** probe the agent with `debug compose-config` and advise a narrower remedy ([1159d1e](https://github.com/NoiXdev/ddev-sync/commit/1159d1e4b879acc1175b1f20f5bafee417075121))
* **addon:** say why the project will not start when DDEV's ssh agent is off ([75c6245](https://github.com/NoiXdev/ddev-sync/commit/75c6245858100144109bf9b7184ccbe99053c147))
* **catalog:** replace the guessed "duplicate user" tolerate-list ([3e2bc70](https://github.com/NoiXdev/ddev-sync/commit/3e2bc702467d0f4bd286b1c1050319fa2dc5114a))
* **catalog:** run create_admin, wp search-replace and flush_cache in the web container ([493afd8](https://github.com/NoiXdev/ddev-sync/commit/493afd87042d572201e688cf6e7fdb8212c2968f))
* **catalog:** scope duplicate-admin tolerate markers per driver ([851acc5](https://github.com/NoiXdev/ddev-sync/commit/851acc55c5d106b70193de83e0e614239697099b))
* **catalog:** tolerate a create_admin driver that has no markers of its own ([49d411f](https://github.com/NoiXdev/ddev-sync/commit/49d411fb43b29f1ccfbcf53022df1b4c60ab1a69))
* **ci:** gate every branch push and check the binaries the sidecar really runs ([529cfa9](https://github.com/NoiXdev/ddev-sync/commit/529cfa92297d2ec2ea53f44897a65a1d0a1c7c60))
* **ci:** release the commit the gates ran on ([ac64b53](https://github.com/NoiXdev/ddev-sync/commit/ac64b530b6d349913ba6ae098afb891787ba6fa1))
* **cli:** ask the project's Deployer once, even on the way to an error ([c9d0d22](https://github.com/NoiXdev/ddev-sync/commit/c9d0d22c51e6b26e898f4e64ebd94281bab7606f))
* **cli:** consolidate all group options to one declaration, fix doctor markers ([7d696f0](https://github.com/NoiXdev/ddev-sync/commit/7d696f09160c1788ff7c183f68de0fb02babbde6))
* **cli:** echo the legacy-path warning synchronously, not only at closing ([5f189a9](https://github.com/NoiXdev/ddev-sync/commit/5f189a9bebca73fcd5110a92ad7dee6c74ab0300))
* **cli:** end an interrupted sync with a sentence, not a traceback ([b2397b1](https://github.com/NoiXdev/ddev-sync/commit/b2397b10faa9db25169ae24bcf973158bce74555))
* **cli:** fail with a message instead of hanging when there is no terminal ([26dc490](https://github.com/NoiXdev/ddev-sync/commit/26dc490088017aa626d00f9d77f92860a0122945))
* **cli:** give _missing_env_file the guard its docstring already claimed ([bf61c23](https://github.com/NoiXdev/ddev-sync/commit/bf61c23f62cfc65843fff63ff725d5f550f86d2a))
* **cli:** hint that a rejected option must precede the subcommand ([b52eecf](https://github.com/NoiXdev/ddev-sync/commit/b52eecfe14c8575668c683c2b3d6d540ba68b75d))
* **cli:** keep step descriptions true and prove the sync colour path ([679eaaa](https://github.com/NoiXdev/ddev-sync/commit/679eaaaa604b48898541801b2e0a86f0cd2457ee))
* **cli:** let doctor's exit code fail on low disk space too ([887b386](https://github.com/NoiXdev/ddev-sync/commit/887b386705d28bd0c9b1cd15216b38cf353646ab))
* **cli:** make 'ddev sync build' restrict setup to feature commands only ([628a24d](https://github.com/NoiXdev/ddev-sync/commit/628a24d997ed89c367792ce4ac6704eb7e90e84b))
* **cli:** make the credentials override probe a real connection check ([6e9094c](https://github.com/NoiXdev/ddev-sync/commit/6e9094cb6777070b77f6f3681093d372523388b1))
* **cli:** name the interrupted step, and a cancelled prompt as cancelled ([c4857c3](https://github.com/NoiXdev/ddev-sync/commit/c4857c37474e286bf781b1f64cf072d0c8b99b0b))
* **cli:** name the real kill switch in the --no-features notice ([e7696fa](https://github.com/NoiXdev/ddev-sync/commit/e7696facb0dbd6a35236f01c89833e1d95bd7806))
* **cli:** point credential errors at the path the gitignore covers ([4e6dba8](https://github.com/NoiXdev/ddev-sync/commit/4e6dba87b44909d8fb06e575160ec8c98b611865))
* **cli:** probe step availability per group so one broken group cannot fail another ([f412396](https://github.com/NoiXdev/ddev-sync/commit/f41239691b0961fc23673ba744a125c2662b9a08))
* **cli:** refuse a step selection with nothing ticked ([512253d](https://github.com/NoiXdev/ddev-sync/commit/512253d74770a2150db002e4a39b8622a282a92f))
* **cli:** refuse an empty target name ([299f635](https://github.com/NoiXdev/ddev-sync/commit/299f635fc28013707c3b8b2919ed20fca4d6ce25))
* **cli:** refuse build combined with --steps/--features/--no-features ([9f50df9](https://github.com/NoiXdev/ddev-sync/commit/9f50df9c862aa2edddf47f6cd7290181b21f5507))
* **cli:** render per-line sources, the hook kind, and the port in --dry-run ([db6bc33](https://github.com/NoiXdev/ddev-sync/commit/db6bc33bfefcea9b0e99f5f77ab44f27be0f3884))
* **cli:** resolve project-root/home/profile-root on the group only ([fc95b36](https://github.com/NoiXdev/ddev-sync/commit/fc95b36a72cb976d23e15360f47c2e74b2b8bc9a))
* **cli:** say a target was written only once it has been checked ([695bec1](https://github.com/NoiXdev/ddev-sync/commit/695bec1b06702575effe38825ebf9831ba9bb94b))
* **cli:** scrub every line the reporter writes ([3ba745e](https://github.com/NoiXdev/ddev-sync/commit/3ba745e1622766f3eaa39315443b4324154cd448))
* **cli:** scrub rclone's S3 keys at -vv and correct false comments ([38beaba](https://github.com/NoiXdev/ddev-sync/commit/38beabadb22d5389e8ce8237eaf7338e92d4ed84))
* **cli:** separate port from path with spaces in endpoint header ([efa685b](https://github.com/NoiXdev/ddev-sync/commit/efa685b9f7cd42b7b925148f7775ee4269d56160))
* **cli:** skip the dead-end remote-file question and stop burying the warning ([6dad6a1](https://github.com/NoiXdev/ddev-sync/commit/6dad6a1aa6b0fa41600ef19173b57b4ef4021b8c))
* **cli:** stop reporting possible damage for an interrupt at a prompt ([ca04c19](https://github.com/NoiXdev/ddev-sync/commit/ca04c19e7f2e8aabbda3d6a57aee3bb5d82d2649))
* **cli:** stop telling users a dry run executes nothing ([22c2478](https://github.com/NoiXdev/ddev-sync/commit/22c2478c07316b8f676d86b31278b1a3d30a4556))
* **cli:** tolerate an empty project block, rename --version to --framework-version ([d4b8efc](https://github.com/NoiXdev/ddev-sync/commit/d4b8efc23c6d7b58b1fab1bdba9f7ccec2bc7500))
* **cli:** warn when the credentials override writes to the ungitignored path ([1e1c6f1](https://github.com/NoiXdev/ddev-sync/commit/1e1c6f1483d92e26bfa1edd8f6f7896b17d012fe))
* **cli:** withhold the output of commands that read credentials ([d8b1f7f](https://github.com/NoiXdev/ddev-sync/commit/d8b1f7fdd7944daddde3ddde2eeb72b7a00b7359))
* **cli:** write only the project file, and report what the check really saw ([a081217](https://github.com/NoiXdev/ddev-sync/commit/a0812178511674a9f335ae26296346d01067ecd8))
* **config:** accept a digit-string port and bound it to 1-65535 ([15211fb](https://github.com/NoiXdev/ddev-sync/commit/15211fb707cdd1047601afa4ec2499ad727ba9b7))
* **config:** close the hole the key check left, and stop claiming too much ([8c523d9](https://github.com/NoiXdev/ddev-sync/commit/8c523d935d152a09c4d61f2ca7f83d9d6dc469ae))
* **config:** describe writer.py whole, and make its one-line claim true ([b0e81f5](https://github.com/NoiXdev/ddev-sync/commit/b0e81f55effc2c08ca6570ba3134c631b3164be6))
* **config:** let merge keys through, and compare neighbours within the file ([7450739](https://github.com/NoiXdev/ddev-sync/commit/7450739740f5055685c921c7c962289480457441))
* **config:** normalize ResolvedTarget.path to a single trailing slash ([f337d07](https://github.com/NoiXdev/ddev-sync/commit/f337d07871105527c251e5f42c744e8eebf90f70))
* **config:** pin the hidden-corruption case, and parse each side once ([6c37d4f](https://github.com/NoiXdev/ddev-sync/commit/6c37d4f34f74b3bac5ffda2c0ddc7b6d6cd346bb))
* **config:** prove the written block is the one that landed ([2fdf7b0](https://github.com/NoiXdev/ddev-sync/commit/2fdf7b0124cb113843cc4e2379d66f4168941b31))
* **config:** recognise {mode, commands} as a list directive ([74ad03e](https://github.com/NoiXdev/ddev-sync/commit/74ad03eafb1bc72ccf77dfff90f4f4062794eb0a))
* **config:** refuse a configuration that names the same key twice ([48a7f1f](https://github.com/NoiXdev/ddev-sync/commit/48a7f1ff7bc242d6a02a9e50bc2d5dcc30ac9c59))
* **config:** refuse a target name YAML did not read as text ([9bfaa04](https://github.com/NoiXdev/ddev-sync/commit/9bfaa04242a2ad2ba42ebde5f639a25fbfc194d6))
* **config:** reject a Deployer host alias that names nothing ([cca2501](https://github.com/NoiXdev/ddev-sync/commit/cca2501d379ae5883b00da7fe5a912836a1b461a))
* **config:** render any key in a merge path, and correct four claims ([a833095](https://github.com/NoiXdev/ddev-sync/commit/a833095f0a382fa3e0879e6d615c9db4d2d37809))
* **config:** resolve target inheritance correctly and name the source file in errors ([9c34e76](https://github.com/NoiXdev/ddev-sync/commit/9c34e76aa5a9db99e34fb694af7e0c8c365532ad))
* **config:** scope the no-password claim and bound a credentials failure ([1ff0d4c](https://github.com/NoiXdev/ddev-sync/commit/1ff0d4cee001e860046ff917792ff6d6b71aaba6))
* **config:** stop advising the committed file for a production password ([7b5f9bc](https://github.com/NoiXdev/ddev-sync/commit/7b5f9bc85e343f745dc2c21c9628b167493b3311))
* **config:** use tuple provenance keys to avoid dotted-key collisions ([f01ce1a](https://github.com/NoiXdev/ddev-sync/commit/f01ce1a6ec847145ee025e12559c6f74ef18d292))
* **db:** connect to DDEV's database without TLS, which it does not offer ([691419e](https://github.com/NoiXdev/ddev-sync/commit/691419eec3236adf2274845d25610d65c3555671))
* **db:** drop the local database before rewriting the dump ([37d0a5f](https://github.com/NoiXdev/ddev-sync/commit/37d0a5f0d9644ebea833426eb4fb36b012691d57))
* **db:** keep TLS where DDEV offers it, and only skip verifying it ([94ebc0e](https://github.com/NoiXdev/ddev-sync/commit/94ebc0e86070a82afa0b8f79492466e90040b519))
* **db:** report a failed dump rewrite as the empty database it leaves ([cb9251e](https://github.com/NoiXdev/ddev-sync/commit/cb9251e36832cb0bb7016509e7a97575a13ea518))
* **db:** say a dump may still carry DEFINER clauses, not that it does ([fca5d0d](https://github.com/NoiXdev/ddev-sync/commit/fca5d0ded09006a60402532813f228e14066d1af))
* **db:** take the half-written copy with a failed DEFINER rewrite ([02469dc](https://github.com/NoiXdev/ddev-sync/commit/02469dc04c43cdb286dcb8d88ce46f2f0f58ed4d))
* **ddev:** validate the docroot where it is read ([914b54b](https://github.com/NoiXdev/ddev-sync/commit/914b54ba3a8d6410589105e9ee5e33c46081e74c))
* **docs:** correct the project-questions ordering rationale ([c85b2b4](https://github.com/NoiXdev/ddev-sync/commit/c85b2b4968ff9e52d461bd2b432975310b73e8a2))
* **doctor:** keep ssh's verdict when condensing its stderr ([8edf99a](https://github.com/NoiXdev/ddev-sync/commit/8edf99af644ea15afd17f8ed77905a6c12c095a2))
* **doctor:** stop clipping the credentials failure detail from the front ([a5c6d02](https://github.com/NoiXdev/ddev-sync/commit/a5c6d02239f77ceafdefba010bbb2c89e74e93bf))
* **drupal:** tolerate a missing sessions table in clear-sessions ([7a51e15](https://github.com/NoiXdev/ddev-sync/commit/7a51e150bbab9ccc722c8e8387912036ba6f6c87)), closes [#3428565](https://github.com/NoiXdev/ddev-sync/issues/3428565)
* **engine:** dispatch hook steps through run_command_entry, not their parent's operation (F9) ([5dc7a44](https://github.com/NoiXdev/ddev-sync/commit/5dc7a4442058ddef0210ecebb72a42914e79300f))
* **engine:** drop the sync: wrapper, accept bare hook entries, preview the ssh port, validate files.paths ([9b3f709](https://github.com/NoiXdev/ddev-sync/commit/9b3f70936994a5cf5c3224bc22be71d843adfe41))
* **engine:** say what a sanitize-only re-run cannot know about the data ([20aa72b](https://github.com/NoiXdev/ddev-sync/commit/20aa72b7799ada7454cc57789ac0f7d164545650))
* **engine:** stop the plan from rendering a db.download scp that never runs ([7af0f18](https://github.com/NoiXdev/ddev-sync/commit/7af0f1892f91452b67bff849f6e493b9a2448e54))
* **engine:** wire EnvRewriteOperation and S3SyncOperation; validate files.paths and post_sync at the shared resolution ([99fb7ea](https://github.com/NoiXdev/ddev-sync/commit/99fb7eaa2fecc5e979544f30e9de84f5e412a63e))
* **env:** catch EOFError on the env-rewrite confirmation prompt ([5efc7ec](https://github.com/NoiXdev/ddev-sync/commit/5efc7ecf9b8786eec696528f911745b0efa77904))
* **env:** count the declaration forms a dotenv loader accepts ([25bdf76](https://github.com/NoiXdev/ddev-sync/commit/25bdf76d283e8b81ee12b8e7d549d8a308d3ea9b))
* **env:** rewrite every occurrence of a duplicated key ([11eef00](https://github.com/NoiXdev/ddev-sync/commit/11eef00a5d5b693ed78b90368eea3d5cba5a3cc1))
* **exec:** expand ${...} placeholders in hook and setup commands ([8004f28](https://github.com/NoiXdev/ddev-sync/commit/8004f28e39dcda6d781719030c8b5424288ac1e5))
* **exec:** run setup commands and hooks in the web container ([6928212](https://github.com/NoiXdev/ddev-sync/commit/6928212de945d44a49c93cd524f24b6cf273d025))
* **features:** add detect comment and use singular setting wording ([2754c78](https://github.com/NoiXdev/ddev-sync/commit/2754c7889e018c78f64140442b59c3f39dcbd405))
* **features:** delete typo3-solr, whose one command does not exist ([6a472dc](https://github.com/NoiXdev/ddev-sync/commit/6a472dcfa08b8ad6c4d80ed5605675e18641d636))
* **features:** derive node-build's install verb from the package manager ([40a5330](https://github.com/NoiXdev/ddev-sync/commit/40a533060e948c560634304aae98bd641ca97f12))
* **features:** drop horizon's non-existent sanitize tables ([536168f](https://github.com/NoiXdev/ddev-sync/commit/536168f30974944d5f405d574cbcbdb9cb13e75e))
* **features:** handle boolean and list-as-settings cases ([a9d6f11](https://github.com/NoiXdev/ddev-sync/commit/a9d6f11d8a34b6dbf2a4e124b10e7bb9d5a430d4))
* **features:** make the package-manager gate asymmetric like applies_to ([188b4c1](https://github.com/NoiXdev/ddev-sync/commit/188b4c1a578ecaaac9db24d9c855643721c6d6fa))
* **features:** render each detect predicate distinctly, not its bare value ([9372d41](https://github.com/NoiXdev/ddev-sync/commit/9372d41d66166d31e80dcc21aa921c78f9785dd4))
* **features:** require a real build script before node-build auto-activates ([a9dd1ad](https://github.com/NoiXdev/ddev-sync/commit/a9dd1ada854ca3933a3a4d737bdb07eb8fd35709))
* **matrix:** override composer's advisory block the way mxtypo312 does ([e205921](https://github.com/NoiXdev/ddev-sync/commit/e205921df120cf1b737f7bbd18437816add950b6))
* **matrix:** require an undeclared imposed key beside an overridden one ([325fe10](https://github.com/NoiXdev/ddev-sync/commit/325fe10d888c3d594b2eaf7cb64a783ab16e614f))
* **matrix:** unblock mxtypo313's install, and pin the composer that blocked it ([dd29a31](https://github.com/NoiXdev/ddev-sync/commit/dd29a3167af2bb122cb943038e7123206b07fb46))
* **operations:** create the typo3 admin with core's backend:user:create ([371337c](https://github.com/NoiXdev/ddev-sync/commit/371337c3bc72a69417e250822270ca1de1dc45da))
* **operations:** exclude non-file entries when matching env candidates ([fc8f72c](https://github.com/NoiXdev/ddev-sync/commit/fc8f72c7130a682c4c5d2dcb931736244a22d367))
* **operations:** give the drush admin the administrator role ([85a6510](https://github.com/NoiXdev/ddev-sync/commit/85a6510540c6e6b106426ba674b00a0ca7d05a2b))
* **operations:** lead with the absent-key sentence, not "cannot be empty" ([360fbf5](https://github.com/NoiXdev/ddev-sync/commit/360fbf552a4eb5759770fbd37f0adc9ad92f03a8))
* **operations:** patch shutil.disk_usage by dotted string, not re-export ([e628014](https://github.com/NoiXdev/ddev-sync/commit/e6280143081430a6123d14fe8ca54fc9262e8cf5))
* **operations:** reject empty remote credential values and restore scrub guard ([2aecb4b](https://github.com/NoiXdev/ddev-sync/commit/2aecb4b4ef5894c2355e2d244859e0f3be6f2696))
* **operations:** reject malformed clear_mail_config keys and narrow create_admin's duplicate check ([370b2c5](https://github.com/NoiXdev/ddev-sync/commit/370b2c5a846ca04563c1a1f21902d523bdc75bdb))
* **operations:** report the reason a container command failed ([6923ecb](https://github.com/NoiXdev/ddev-sync/commit/6923ecb3f9594d3b9dcddb9d30326bf1c21aa418))
* **placeholders:** reject a docroot that can escape the project root ([e117017](https://github.com/NoiXdev/ddev-sync/commit/e117017244bc0393b8a4246e73810f784e3241f6))
* **placeholders:** reject a docroot the shell would reinterpret ([01d61c1](https://github.com/NoiXdev/ddev-sync/commit/01d61c1afb3d4ee941f52cdf2a290857d00c98d2))
* **placeholders:** require at least one char in the SQL identifier pattern ([ff02a80](https://github.com/NoiXdev/ddev-sync/commit/ff02a80248f569e43acd4a8141616716efeade9e))
* **placeholders:** validate ${WP_TABLE_PREFIX} and ${SYMFONY_USER_TABLE} ([6987127](https://github.com/NoiXdev/ddev-sync/commit/698712766ba51635c855adb0fc01fb5eeb24d967))
* **plan:** name the env defaults a sync may write ([b2e2db4](https://github.com/NoiXdev/ddev-sync/commit/b2e2db41c3e65cb7a11c5b03b8adc3c1122381c0))
* **plan:** refuse a malformed env.default at plan time ([7fac92d](https://github.com/NoiXdev/ddev-sync/commit/7fac92d227a7b3dcbcb6b8b2eb0fdb975b6cc477))
* **plan:** reject a malformed env.file with a ConfigError instead of a TypeError ([99cd68f](https://github.com/NoiXdev/ddev-sync/commit/99cd68f20113cf9922f090bc6d33682ba441d63a))
* **preflight:** keep doctor's checklist when a sanitize rule cannot be parsed ([f8cd30a](https://github.com/NoiXdev/ddev-sync/commit/f8cd30adbe05b3080630b18ab100550adba1bae2))
* **preflight:** keep doctor's web probe from raising and make its tests hermetic ([5ea0b50](https://github.com/NoiXdev/ddev-sync/commit/5ea0b50ab2f89faf022331fb15e216ec547c66eb))
* **preflight:** stop a database run whose credentials do not resolve ([88dbe0d](https://github.com/NoiXdev/ddev-sync/commit/88dbe0d6393941232b9586cfcff589f0b8c7477b))
* **profiles:** add missing anonymise/reset-password sanitize rules; conformance test backstops it ([acdfd23](https://github.com/NoiXdev/ddev-sync/commit/acdfd23d1ac997c8acf9d4d3d4f3b5dbf027d7f4))
* **profiles:** blank laravel's URL keys so the host pins decide ([0300412](https://github.com/NoiXdev/ddev-sync/commit/030041251b0f7ef96513efdbf0e15b6ac8eb5e0a))
* **profiles:** drop the baked-in Deployer shared/ convention ([e89da9f](https://github.com/NoiXdev/ddev-sync/commit/e89da9fba811704f065cac269fb5256cb7eff5c5))
* **profiles:** impose a local MAIL_URL so laravel's mail pins decide ([9cb7af6](https://github.com/NoiXdev/ddev-sync/commit/9cb7af6672d07b68f131a148f6276dac117ceff0))
* **profiles:** impose laravel's CACHE_STORE again ([7fdd107](https://github.com/NoiXdev/ddev-sync/commit/7fdd1075b7cf15792862d8e40834741001862ca0))
* **profiles:** impose the pre-11 cache key too, and state what the change delivers ([8baeefb](https://github.com/NoiXdev/ddev-sync/commit/8baeefba908e6c7e3b0a15e272ac6ef6e44cb1fe))
* **profiles:** make the typo3 profile work on a stock TYPO3 13 ([4a86a1c](https://github.com/NoiXdev/ddev-sync/commit/4a86a1cb5a6ecf3946abc45cff32eda04c2b53c4))
* **profiles:** restore reset-fe-passwords in typo3@9/[@10](https://github.com/10) ([bb5b7cf](https://github.com/NoiXdev/ddev-sync/commit/bb5b7cf22ac4e7e1c9faeb2e2bb7f9736bdbbc5e))
* **profiles:** typo3@11 cannot create a backend admin, so it no longer tries ([dd8d759](https://github.com/NoiXdev/ddev-sync/commit/dd8d759782b8d08672d6e9845e943557e05e26ef))
* **release:** normalise pre-release identifiers the way PEP 440 does ([d725746](https://github.com/NoiXdev/ddev-sync/commit/d72574631d81b8495c8c58097f69d1ec8d2193a2))
* **render:** include post_sync-only sources in the legend ([f464396](https://github.com/NoiXdev/ddev-sync/commit/f46439697ad6f248a2ee2f31c37f7d83885271f5))
* **s3:** add Alpine's sbin directories to rclone's pinned PATH ([c4c05fd](https://github.com/NoiXdev/ddev-sync/commit/c4c05fd2006b4c5a30275395c319dd8f146cd2bf))
* **sanitize:** add tolerate_missing_table so a missing scheduler table can't abort the sync ([da1aed2](https://github.com/NoiXdev/ddev-sync/commit/da1aed27bcfd6805fd0c601eef94bfccb36a8076))
* **sanitize:** expand ${...} placeholders in every sanitize rule parameter ([81431e2](https://github.com/NoiXdev/ddev-sync/commit/81431e292be738b1142cb789e45e2bcccd8109c7))
* **sanitize:** read the WordPress prefix from the remote, and fold table-name case ([1416acb](https://github.com/NoiXdev/ddev-sync/commit/1416acb8c7119311acfae0ffda01a9f31d9b143c))
* **sanitize:** resolve placeholders lazily and add ${WP_TABLE_PREFIX} ([3875b1f](https://github.com/NoiXdev/ddev-sync/commit/3875b1fb6fd1c97004319ee8174a848471f15f6b))
* **sanitize:** resolve the production URL instead of shipping a placeholder ([86da624](https://github.com/NoiXdev/ddev-sync/commit/86da6246d732475768b089a73bf6cf7359b70a9d))
* **sanitize:** tolerate missing optional tables across every profile ([14f1b94](https://github.com/NoiXdev/ddev-sync/commit/14f1b94bcb94224291af90935dcba326911dc813))
* **security:** shlex.quote remote shell arguments; pin the probe script exactly; clean error on closed stdin ([351e259](https://github.com/NoiXdev/ddev-sync/commit/351e25987ee92864360b0be98550a955ba2520ee))
* terminate each env-file probe statement before the next one ([7d6ff13](https://github.com/NoiXdev/ddev-sync/commit/7d6ff135bf0b53b46f008d3d58f1ab852d021291))
* **tests:** mount the web stand-ins at /var/www/html like DDEV does ([3cb44ad](https://github.com/NoiXdev/ddev-sync/commit/3cb44adbf39c5f61db6fc9328524f371fbee0509))
* **tests:** restore the remote-probe guard, and correct what verification costs ([21d758d](https://github.com/NoiXdev/ddev-sync/commit/21d758d2495a0c71f0a837cf37b82388889a613e))
* **tests:** stop test_all_profiles from tripping the legacy-terms scanner ([c33bf93](https://github.com/NoiXdev/ddev-sync/commit/c33bf93e789b62505dd33301d16dea9b704fd346))
* **test:** type the target keys that are deliberately not strings ([58c186d](https://github.com/NoiXdev/ddev-sync/commit/58c186de177ac715cf1a316efb0e18c9807aab0d))
* **tools:** write the version into uv.lock too, and run on any python3 ([c8aba2b](https://github.com/NoiXdev/ddev-sync/commit/c8aba2bd7572f7d2b2cfc72459014900b61ced51))
* **transport:** canonicalise project root and fix false comments ([9af5795](https://github.com/NoiXdev/ddev-sync/commit/9af5795d90e534b658897647b15668fcbd00581e))
* **transport:** say where Deployer belongs when no `dep` is found ([5bebc1b](https://github.com/NoiXdev/ddev-sync/commit/5bebc1b020080839e0b9f38205d6cb5521413378))
* **transport:** translate the workdir onto the container's mount point ([a72cba4](https://github.com/NoiXdev/ddev-sync/commit/a72cba41fe94f19de5db42808c8cef3592d8180e))
* **typo3-processedfiles:** derive the path from the real docroot ([562a48f](https://github.com/NoiXdev/ddev-sync/commit/562a48f8687fd961ed3519780f5d10aa91721553))


### Performance Improvements

* **addon:** announce a pull only when there is one to announce ([ecd0e5f](https://github.com/NoiXdev/ddev-sync/commit/ecd0e5f83a4ad546b8a07f4b6bd9c8f16df10742))

