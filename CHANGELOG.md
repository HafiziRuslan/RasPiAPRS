# CHANGELOG

All notable changes to this project will be documented in this file.

## [beta17] - (2026-12-16T13:32:34+08:00)

- 27 commit(s) contributed to the release.
- 30 day(s) passed between releases.

### 🚀 Features in beta17

- [92d152c](https://github.com/HafiziRuslan/RasPiAPRS/commit/92d152cee9cc3b4a3a07afd813b290238570fbb6) refactor(notifications): replace Telegram/WhatsApp/Signal loggers with Apprise *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-10T21:16:41+08:00*
- [7092436](https://github.com/HafiziRuslan/RasPiAPRS/commit/70924369ad2a71bfe596560ac75678bdaf27246f) feat(main): add support for D-Star and M17 protocols *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T15:59:47+08:00*
- [c3e183a](https://github.com/HafiziRuslan/RasPiAPRS/commit/c3e183ad457c3d2d9cad57a0b36496c1d2a7799a) feat(mmdvm): add private/public mode support for digital modes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-25T21:23:21+08:00*

### 🐛 Bug Fixes in beta17

- [752cc39](https://github.com/HafiziRuslan/RasPiAPRS/commit/752cc392ca98e71b70d02e57702716a6e8a04c3c) fix(symbols): correct symbol description order *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-06T23:09:08+08:00*
- [a5ce2eb](https://github.com/HafiziRuslan/RasPiAPRS/commit/a5ce2eb364d17260ce66563d1827fcbc2305f9ba) fix(position): simplify symbol lookup logic in position reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-06T22:58:20+08:00*
- [f478cf9](https://github.com/HafiziRuslan/RasPiAPRS/commit/f478cf9a0903a7ebd7a004614c14140a48c25a85) fix(main): remove spaces from section names in mmdvm parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-06T19:52:23+08:00*
- [a46176b](https://github.com/HafiziRuslan/RasPiAPRS/commit/a46176bd5a2257c5fa2700e4319304b094d5e613) refactor(config): standardize config keys *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T19:39:33+08:00*
- [14d47a8](https://github.com/HafiziRuslan/RasPiAPRS/commit/14d47a8862b4781510f48b4c1e39b92ea59acadf) fix(config): correct SystemFusion key case *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T19:33:40+08:00*
- [620f372](https://github.com/HafiziRuslan/RasPiAPRS/commit/620f372b70e3ee439199983eda46b8e9f4896be5) fix(config): adjust selfonly default values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T17:27:52+08:00*
- [18f1125](https://github.com/HafiziRuslan/RasPiAPRS/commit/18f11256702bfa41446dc338fc3accfd881599cc) refactor(config): rename config keys and simplify mode parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-26T00:06:32+08:00*
- [89b5d26](https://github.com/HafiziRuslan/RasPiAPRS/commit/89b5d2675b4771d0b864d131d62f0605516be134) refactor(config): simplify config keys and mode logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-25T23:46:31+08:00*
- [35a4048](https://github.com/HafiziRuslan/RasPiAPRS/commit/35a4048fad1ee80efcfd0da4a7ea4c53f09b1fcf) fix(config): quote system fusion and dmr network config keys *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-25T22:48:36+08:00*
- [4f018d5](https://github.com/HafiziRuslan/RasPiAPRS/commit/4f018d5f6da692aa0884320139eafd63c24827a3) fix(config): update default to_call *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-17T11:23:31+08:00*
- [bc36b8e](https://github.com/HafiziRuslan/RasPiAPRS/commit/bc36b8ec389cbc3bed8dad0ad3dee7c3b6b6047f) build(release): bump version to 0.1b17 and update dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-17T11:16:47+08:00*

### 🚜 Refactor in beta17

- [7fc1b89](https://github.com/HafiziRuslan/RasPiAPRS/commit/7fc1b892b9af4bde552d36c888debe7b2ede4792) refactor(notification): simplify apprise import usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-16T13:32:34+08:00*
- [57bc5fc](https://github.com/HafiziRuslan/RasPiAPRS/commit/57bc5fc673f4737a19d674b2dc9a71bd781462d2) refactor(main): move send_header after reload *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-10T22:00:27+08:00*
- [ee4964b](https://github.com/HafiziRuslan/RasPiAPRS/commit/ee4964bb26f56da4835e1855bce9933cc0f1ffbb) refactor(notification): simplify apprise notification body formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-10T21:50:05+08:00*
- [9c8d916](https://github.com/HafiziRuslan/RasPiAPRS/commit/9c8d9161fbbeaad8e97abe700e51da49c5254ad0) refactor(apprise): migrate notifications to apprise_api *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-10T21:37:13+08:00*
- [ed13678](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed13678447d7de47ecab30e6b2489f837d284878) refactor(notification): add Apprise dependency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-10T20:46:14+08:00*
- [dcdf640](https://github.com/HafiziRuslan/RasPiAPRS/commit/dcdf640902f37257a7b9b8b43d54a8c88f650272) refactor(config): add case-insensitive dict for config *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T17:20:43+08:00*
- [5a1320e](https://github.com/HafiziRuslan/RasPiAPRS/commit/5a1320ea3d2607f6ba3c15df03662f311bf2d1c0) refactor(main): clean up whitespace and simplify function calls *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T16:01:38+08:00*
- [de26539](https://github.com/HafiziRuslan/RasPiAPRS/commit/de26539972fcbd3c1de7af4437097bc46bb1721a) refactor(core): reorganize aprsthursday aprmysunday config *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-17T11:33:29+08:00*

### ⚙️ Miscellaneous Tasks in beta17

- [53a7443](https://github.com/HafiziRuslan/RasPiAPRS/commit/53a74434bf4404c1fcf0e9bbfff4b4ebc378acff) chore(deps): update idna dependency to 3.21 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T16:07:19+08:00*
- [cee1a07](https://github.com/HafiziRuslan/RasPiAPRS/commit/cee1a07f57b8cb6716205d0b4dae484e57c1ddb9) chore(config): add SVX server to env and config *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-05T15:41:13+08:00*
- [42983ce](https://github.com/HafiziRuslan/RasPiAPRS/commit/42983ce4271b1f3f97b4bdee0747d3eb37313327) chore(deps): upgrade gpsdclient to 1.4.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-04T05:33:37+08:00*
- [d834196](https://github.com/HafiziRuslan/RasPiAPRS/commit/d834196a8c56cd73d5d4efd5046d6fa7773d3d56) chore(dependabot): disable pip dependency updates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-12-04T05:29:40+08:00*
- [3fac30d](https://github.com/HafiziRuslan/RasPiAPRS/commit/3fac30dbce52cb547aa8cbde3f9977f25dc1a40d) chore(deps): bump certifi to 2026.11.20 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-25T21:03:21+08:00*

---

## [beta16] - (2026-11-17T01:59:46+08:00)

- 29 commit(s) contributed to the release.
- 36 day(s) passed between releases.

### 🚀 Features in beta16

- [7dda386](https://github.com/HafiziRuslan/RasPiAPRS/commit/7dda3867658391658257dff0eb070d45044e3855) feat(aprs): add m7cov worldwide aprs check-in support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-10T01:50:26+08:00*
- [6e74496](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e74496fdd3736bdf89ecab00d346a20ffa8b975) feat(main): enhance ssid validation and support alphanumeric values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-05T21:17:04+08:00*
- [e16fff2](https://github.com/HafiziRuslan/RasPiAPRS/commit/e16fff2b52dfcf0dd0217ad401c72ffa426282d6) feat(config): add PKTNet configuration option *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-03T04:02:31+08:00*
- [e2a87ca](https://github.com/HafiziRuslan/RasPiAPRS/commit/e2a87cab684756eb89608ecf7ecaca3017189cba) feat(.gitmodules): add aprs-spec submodule *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T00:47:59+08:00*

### 🐛 Bug Fixes in beta16

- [fcb348b](https://github.com/HafiziRuslan/RasPiAPRS/commit/fcb348bc6cfb3a70428f60ef3fb732ff6c43037a) refactor(main): consolidate imports and reorganize location tracking *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-11T23:04:29+08:00*
- [6214e9f](https://github.com/HafiziRuslan/RasPiAPRS/commit/6214e9f0fb3f3822fb13942df190340e51e6017b) fix(src): fix eqns list and telemetry calc, update uv *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-05T20:48:13+08:00*
- [d7e6983](https://github.com/HafiziRuslan/RasPiAPRS/commit/d7e6983ca226dee4100fde83685cab7691f810ce) refactor(main): simplify log file naming convention *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-03T02:38:05+08:00*
- [5295e2e](https://github.com/HafiziRuslan/RasPiAPRS/commit/5295e2e975146a49b4b288802fea6e41638c9243) refactor(main): fix header formatting in send_header method *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-28T00:35:25+08:00*
- [42e0a27](https://github.com/HafiziRuslan/RasPiAPRS/commit/42e0a27b105da8c6c9d41f9f066bd309f8c36f7c) refactor(all): cleanup code and update ruff configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-25T07:56:17+08:00*

### 🚜 Refactor in beta16

- [c225ae2](https://github.com/HafiziRuslan/RasPiAPRS/commit/c225ae2ee1704d0c53b923b3819783688e5e17ab) refactor(config): reorganize PKTNet configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-17T01:59:46+08:00*
- [87a69c1](https://github.com/HafiziRuslan/RasPiAPRS/commit/87a69c18a3e87dd6675c39ceb6da196a4897ec2c) refactor(aprs): shorten variable names and optimize sender thread startup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-28T00:19:10+08:00*
- [009136d](https://github.com/HafiziRuslan/RasPiAPRS/commit/009136d4a800fb1ce2733fc21403f634b1b19595) refactor(aprs.traffic): use named logger for APRS *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-27T23:44:10+08:00*
- [d826208](https://github.com/HafiziRuslan/RasPiAPRS/commit/d8262083f218c750683a5a57b0ddd004b74fb54c) refactor(gitignore): add .git* and remove .github *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T00:47:11+08:00*
- [77b6fab](https://github.com/HafiziRuslan/RasPiAPRS/commit/77b6fabc2524105c333c30e50422fcc9aa02769e) refactor(misc): reorganize images to img directory *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T00:39:35+08:00*

### 📚 Documentation in beta16

- [257307a](https://github.com/HafiziRuslan/RasPiAPRS/commit/257307ac348a31d5e619dbd55e63e8f790a6ed23) docs(README): update systemd service setup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-03T05:37:09+08:00*
- [dde1301](https://github.com/HafiziRuslan/RasPiAPRS/commit/dde1301f621f7a0a44bc16bb0593c2c3d28d1e58) chore(docs): remove deprecated APRS SSID recommendations *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T01:00:13+08:00*
- [57a8865](https://github.com/HafiziRuslan/RasPiAPRS/commit/57a8865d0d4563e637fa9f789cee25ad2f1a7c63) docs(symbols): switch to APRS-Symbols.pdf *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T00:58:46+08:00*
- [3f1cfaa](https://github.com/HafiziRuslan/RasPiAPRS/commit/3f1cfaa60a10119a2ecb3a6425139d4b6481af1f) docs(APRS101.pdf): remove obsolete PDF *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T00:47:40+08:00*
- [269ab84](https://github.com/HafiziRuslan/RasPiAPRS/commit/269ab842e139fc4355bc4d4b8c88de2ed554340a) docs(misc): move documentation files to docs directory *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T00:42:05+08:00*
- [45f772a](https://github.com/HafiziRuslan/RasPiAPRS/commit/45f772a938a36538bf9518feb9637d163f37219e) docs(README): update repository URL *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-12T23:09:34+08:00*

### 🧪 Testing in beta16

- [a9b148f](https://github.com/HafiziRuslan/RasPiAPRS/commit/a9b148f52aabc9f93806b06a3c64063fc5efb176) chore(aprsspec): update submodule to latest commit *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-10T01:28:41+08:00*

### ⚙️ Miscellaneous Tasks in beta16

- [e027173](https://github.com/HafiziRuslan/RasPiAPRS/commit/e027173f8689b83380811e563041c99ca8acd08f) chore(deps): update dependencies and reformat lock files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-11-03T03:21:37+08:00*
- [c6931bf](https://github.com/HafiziRuslan/RasPiAPRS/commit/c6931bf2ea80dbadfb32783c21c3e0a94413cbce) chore(deps): update certifi and multidict *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-25T04:22:57+08:00*
- [0b14e25](https://github.com/HafiziRuslan/RasPiAPRS/commit/0b14e25b9cbd75b7a0284ebd328b9af44527d48e) build(deps): upgrade python-dateutil to 3.0.0 and add python 3.16 support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-22T21:50:07+08:00*
- [b4060f9](https://github.com/HafiziRuslan/RasPiAPRS/commit/b4060f9ba5f1d91fa420fb022131769828409b66) chore(dependencies): update certifi to v2026.10.19 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-21T01:01:10+08:00*
- [a052610](https://github.com/HafiziRuslan/RasPiAPRS/commit/a0526102aaf8b23d74c69ad06b51ed7cd40c595e) chore(sbom): update sbom metadata *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-16T21:06:34+08:00*
- [5e057fc](https://github.com/HafiziRuslan/RasPiAPRS/commit/5e057fc98ffdc2d69111e4a1be225a7f6e8d01d4) chore(gitignore): update .gitignore with comprehensive templates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-16T21:06:01+08:00*
- [1325108](https://github.com/HafiziRuslan/RasPiAPRS/commit/1325108d5ed80c0c47959080783f4b5221b7d850) chore(msg): change SARES and KV50S event timezones to utc *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-13T00:28:40+08:00*
- [7be96bb](https://github.com/HafiziRuslan/RasPiAPRS/commit/7be96bb34a6634a8d8e86610ef869962e787610e) build(project): bump version to 0.1b16 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-12T23:08:23+08:00*

---

## [beta15] - (2026-10-11T20:53:54+08:00)

- 45 commit(s) contributed to the release.
- 67 day(s) passed between releases.

### 🚀 Features in beta15

- [b63dfda](https://github.com/HafiziRuslan/RasPiAPRS/commit/b63dfda6bbf88a9b1802e42cd86fb2ce04ff41d7) feat(main): add message tracking after successful send *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-12T17:49:25+08:00*
- [892d7af](https://github.com/HafiziRuslan/RasPiAPRS/commit/892d7afd7754d26bc6d51ea5cb02e1a6453a2595) feat(config): add KV50S APRS Friday transmission support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-07T19:50:32+08:00*
- [61a2f09](https://github.com/HafiziRuslan/RasPiAPRS/commit/61a2f095bb39ca18482b70f409d72e668e218620) feat(aprs): implement APRS query command handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-04T06:44:48+08:00*
- [ab9b565](https://github.com/HafiziRuslan/RasPiAPRS/commit/ab9b56540cab2745da63b49209a369c7e4c64c8a) refactor: adjust parameter order and delay range in _send_one_with_delay *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-12T01:28:09+08:00*
- [b25475d](https://github.com/HafiziRuslan/RasPiAPRS/commit/b25475d327abe3df8f59ce3c1c66a6d8af75bab1) feat(logging): add duplicate message filter to logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T12:12:01+08:00*
- [ecb446f](https://github.com/HafiziRuslan/RasPiAPRS/commit/ecb446f3bba13b702bfe2c4e5b1638d7a53efa80) feat(aprs): add myanet, ticanet, thursdaycr, matutina support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T10:26:15+08:00*

### 🐛 Bug Fixes in beta15

- [588b03f](https://github.com/HafiziRuslan/RasPiAPRS/commit/588b03f6318a7761158954ecbe8068b2f8e46aa5) fix(aprs): correct RAM units and equation in header *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-16T02:39:42+08:00*
- [0124b2f](https://github.com/HafiziRuslan/RasPiAPRS/commit/0124b2f4496799f47c848c86d4a98f15fd29cf1e) fix(satellite): compute used satellites from list *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-15T21:21:31+08:00*
- [3beb0d7](https://github.com/HafiziRuslan/RasPiAPRS/commit/3beb0d7824f9dacf99dd9d92f1b660c8267b389d) fix(uptime): strip spaces from parsed uptime string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-13T04:25:29+08:00*
- [cc9fa92](https://github.com/HafiziRuslan/RasPiAPRS/commit/cc9fa924587b42f34460b763fe3eb8934dbd83c3) fix(stats): strip digits and simplify history *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-13T04:21:50+08:00*
- [9c5d493](https://github.com/HafiziRuslan/RasPiAPRS/commit/9c5d493912e8932ec223720acb40e374bae57a99) style(messages): update message formatting for consistency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-10T17:23:50+08:00*
- [6a2b94c](https://github.com/HafiziRuslan/RasPiAPRS/commit/6a2b94ce826f7c70c68da7ee3468fd210a93578f) fix(ticanet): fix command not found error *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T14:53:24+08:00*
- [6f71ecb](https://github.com/HafiziRuslan/RasPiAPRS/commit/6f71ecbb64a7ce275f9e0796124823536c6f5e88) fix(aprs): update to_call and unproto path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T14:43:07+08:00*

### 💼 Other in beta15

- [3a31181](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a3118150ee38d507a4ab8fbcad5f4c4f86daf30) Update sares link *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-25T08:53:39+08:00*
- [c8a75d6](https://github.com/HafiziRuslan/RasPiAPRS/commit/c8a75d658d93e8698f2f63347c987c999a9870ee) i18n(messages): rename weekday messages, guard formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T12:52:12+08:00*

### 🚜 Refactor in beta15

- [ebf00c1](https://github.com/HafiziRuslan/RasPiAPRS/commit/ebf00c19a8125666ff1fa7eff83a50448fe9a40d) refactor(traffic): move net variable assignment inside conditional *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-22T17:06:58+08:00*
- [cbb26d1](https://github.com/HafiziRuslan/RasPiAPRS/commit/cbb26d1ff57cc758ca1088b80bf1bc9bae4653b2) refactor(scheduler): send due messages sequentially instead of in parallel *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-17T18:34:45+08:00*
- [c30c220](https://github.com/HafiziRuslan/RasPiAPRS/commit/c30c220f038093843921ce8c026a4e0e1aab0543) refactor(gps): reverse iteration order *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-15T21:40:12+08:00*
- [52fdf46](https://github.com/HafiziRuslan/RasPiAPRS/commit/52fdf46ecffaea433437e235db2ad10e5e9337bd) refactor(telemetry): standardize APRS Friday KV50S message name *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-13T03:26:08+08:00*
- [ab888b5](https://github.com/HafiziRuslan/RasPiAPRS/commit/ab888b58414b00fc9b425379597edc92bb01f68f) refactor(header): use real-time for header transmission *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-27T02:43:28+08:00*
- [390bfbe](https://github.com/HafiziRuslan/RasPiAPRS/commit/390bfbe1a34496abb1266cd8c9e29dfecd671589) refactor(main): extract file handler helper *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T12:31:50+08:00*
- [8022574](https://github.com/HafiziRuslan/RasPiAPRS/commit/8022574bf73069efb4efbcba6f61b11bead71b02) refactor(main): split template into command and message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T11:53:08+08:00*
- [7ecee93](https://github.com/HafiziRuslan/RasPiAPRS/commit/7ecee932337e0031e6e38716899fa10a87825cea) refactor(messages): replace datetime.timezone.utc with defined timezone objects *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T09:26:43+08:00*

### 📚 Documentation in beta15

- [b117dc0](https://github.com/HafiziRuslan/RasPiAPRS/commit/b117dc0009d279f001505f87b4d697b21a081bcb) docs(readme): update metrics descriptions and images *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-14T02:05:40+08:00*
- [41e7547](https://github.com/HafiziRuslan/RasPiAPRS/commit/41e7547e5f409000ff30da1294635e9425b5948e) docs(readme): update telemetry example callsign reference *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-13T03:26:22+08:00*
- [cd26240](https://github.com/HafiziRuslan/RasPiAPRS/commit/cd26240d6814b722fbc3e743fef75f46208f48c0) docs(misc): add APRS queries reference document *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-10T17:23:02+08:00*
- [6ae1a02](https://github.com/HafiziRuslan/RasPiAPRS/commit/6ae1a02d24aa5a1d70dddf34a86ae705bbc171c0) docs(readme): remove event number column from table *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-10T22:43:23+08:00*

### 🎨 Styling in beta15

- [d577fe6](https://github.com/HafiziRuslan/RasPiAPRS/commit/d577fe6b47dc5ca515c65b75d1fc88b6c7275095) style(config): add spaces around equals signs in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-05T22:55:06+08:00*

### ⚙️ Miscellaneous Tasks in beta15

- [9cf79f5](https://github.com/HafiziRuslan/RasPiAPRS/commit/9cf79f5d374d8cc8e54b8a8313ffd900e2b2cca0) chore(deps): update aiohttp and multidict *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-11T20:53:54+08:00*
- [8a2ed5c](https://github.com/HafiziRuslan/RasPiAPRS/commit/8a2ed5c9d049e8d8b340ddd5637be6f6a7499089) chore(deps): bump python-dotenv and tzdata versions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-10-05T22:58:55+08:00*
- [c2aac5b](https://github.com/HafiziRuslan/RasPiAPRS/commit/c2aac5be27b6e7df484fc0c1ae9e1e9252d09c3f) build(deps): bump MyAlbum/purge-cache from 2 to 3 *by [@dependabot[bot]](https://github.com/dependabot[bot]) on 2026-10-01T00:13:24+08:00*
- [0c6f8ac](https://github.com/HafiziRuslan/RasPiAPRS/commit/0c6f8acfeae9f128517e92bba6bcaa0df3897a85) chore(sbom): update sbom metadata *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-24T22:21:44+08:00*
- [36a7b1a](https://github.com/HafiziRuslan/RasPiAPRS/commit/36a7b1a98e0bbbd9255e0f95854af5c5b9698694) chore(deps): update idna, multidict, propcache, yarl *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-22T17:07:40+08:00*
- [8867068](https://github.com/HafiziRuslan/RasPiAPRS/commit/8867068c5e1728a6003b8a413817cca56afce94c) chore(config): configure APRS symbol to 'a' in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-16T15:41:13+08:00*
- [6ac12b6](https://github.com/HafiziRuslan/RasPiAPRS/commit/6ac12b6fd4d490073666cfc09646aa623dfd588e) chore(sbom): update serial, timestamp, uv *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-16T03:58:00+08:00*
- [6f1b491](https://github.com/HafiziRuslan/RasPiAPRS/commit/6f1b4910393b1d03932a3dd5b51252a234b96630) chore(dependencies): update tzdata to version 2026.4 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-15T21:28:02+08:00*
- [6dda801](https://github.com/HafiziRuslan/RasPiAPRS/commit/6dda8018161d170b9689f9586c090fd6eae13c89) chore(config): update default APRS symbol table *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-14T02:24:34+08:00*
- [95a9faa](https://github.com/HafiziRuslan/RasPiAPRS/commit/95a9faa807a540d05085e1bef215aa5418d8658a) chore(deps): update multidict to 6.8.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-10T17:24:18+08:00*
- [72d1a1b](https://github.com/HafiziRuslan/RasPiAPRS/commit/72d1a1b8f4652db5846e326e6b9185bd48acd4f7) chore(deps): update anyio to version 4.15.1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-07T19:45:33+08:00*
- [fa99c30](https://github.com/HafiziRuslan/RasPiAPRS/commit/fa99c30d2a6fc33a8e8c62b6a2b3969a722e83e6) chore(deps): update anyio@4.15.0, add typing-extensions@4.16.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-09-04T06:41:09+08:00*
- [5bb172d](https://github.com/HafiziRuslan/RasPiAPRS/commit/5bb172dc075661c15057a8d1817fac1359e4e7cd) chore(deps): bump idna and python-dotenv *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-26T15:51:04+08:00*
- [49b2edc](https://github.com/HafiziRuslan/RasPiAPRS/commit/49b2edc79e48387d5ea93b6bda0d479b42f36081) chore(message): remove myanet and ticanet support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-12T00:43:01+08:00*
- [b78e44f](https://github.com/HafiziRuslan/RasPiAPRS/commit/b78e44fa65927cd4f1dfe736a7b4e7c40c10e5e1) chore(version): bump version to 0.1b15 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T07:37:16+08:00*
- [48dca60](https://github.com/HafiziRuslan/RasPiAPRS/commit/48dca60f24509c602230c260d8b57c0f7542ec44) ci(actions): adjust artifact naming and telegram *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-09T07:17:32+08:00*

---

## [beta14] - (2026-08-06T05:04:22+08:00)

- 40 commit(s) contributed to the release.
- 36 day(s) passed between releases.

### 🚀 Features in beta14

- [375e77e](https://github.com/HafiziRuslan/RasPiAPRS/commit/375e77e6cafbf8b10ea232b03d1e6106c316086a) refactor(time): use zoneinfo for asia/kuala_lumpur *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-06T05:04:22+08:00*
- [adb93d5](https://github.com/HafiziRuslan/RasPiAPRS/commit/adb93d564ef37423eed8412ee2506f7d36a8aeb9) feat(dependencies): add tzdata dependency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-06T04:31:33+08:00*
- [923a4b0](https://github.com/HafiziRuslan/RasPiAPRS/commit/923a4b0c1e0b7e6d0cd9e59d69de992ee81e5b6b) feat(src): Add APRSSARES and APRSMX event support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-04T03:42:15+08:00*
- [6b905f0](https://github.com/HafiziRuslan/RasPiAPRS/commit/6b905f0ea2f850cc67e8508b0b8e7e16ab6d987c) feat(mic_e): add MicEEncoder class for Mic-E encoding *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T06:59:29+08:00*
- [0e83fed](https://github.com/HafiziRuslan/RasPiAPRS/commit/0e83fed8d26a14bc4984a0de380caabcf9e577bd) refactor(server): optimize Mic-E implementation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T06:08:26+08:00*
- [e8bdb71](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8bdb718855ba2f184e008cc99ac885cc7732d12) feat(filter): add u/call to filter parts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T23:43:20+08:00*
- [8bf215c](https://github.com/HafiziRuslan/RasPiAPRS/commit/8bf215c1133f18ad0fecc4f9115bb5993b380b99) feat(sysinfo): add hardware model to osinfo *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T22:48:08+08:00*
- [f5d5cb0](https://github.com/HafiziRuslan/RasPiAPRS/commit/f5d5cb0df78636ff2a0dcbcf96e5536d9b883145) style(code): remove dead comment lines *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T10:35:55+08:00*
- [9146645](https://github.com/HafiziRuslan/RasPiAPRS/commit/914664589850eab3f0d3727cec1f8fe2e47d1f2b) feat(main): add callback log handler and improve APRS packet logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T10:12:30+08:00*
- [a94a078](https://github.com/HafiziRuslan/RasPiAPRS/commit/a94a07874edf1fd877a77a34d08dc6bdc4df950a) feat(aprsis): support multiple APRS-IS servers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T06:25:39+08:00*
- [1358347](https://github.com/HafiziRuslan/RasPiAPRS/commit/1358347734a2421613c00d4d21ebeb83fb4d5633) feat(core): bump version to 0.1b14 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T06:24:35+08:00*

### 🐛 Bug Fixes in beta14

- [0767bb5](https://github.com/HafiziRuslan/RasPiAPRS/commit/0767bb50024695339d3d4d7207d7dda592e7f8a4) fix(main): fix missing fi in update_application function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-29T18:05:54+08:00*
- [ce11287](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce11287b34f19c75ef1d9f8b66f5430e75a5de07) fix(auth): ensure proper git cache cleanup and script restart after successful update *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-29T16:50:13+08:00*
- [f178c7d](https://github.com/HafiziRuslan/RasPiAPRS/commit/f178c7dfae56a9fc9c08c5b348cf977d9ad739f0) fix(main): correct callsign variable in group filter *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-21T12:22:31+08:00*
- [734bc71](https://github.com/HafiziRuslan/RasPiAPRS/commit/734bc712dbf161afe0f3d8559ee34008c54d93f5) fix(auth, data): rename variables to follow naming conventions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-06T23:50:08+08:00*
- [a7fb5c9](https://github.com/HafiziRuslan/RasPiAPRS/commit/a7fb5c97b2fa2305bf7c6d681c3e81ba56d42eb7) refactor(mic_e): prefix mmdvm_ to log-related *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T09:18:58+08:00*
- [86060de](https://github.com/HafiziRuslan/RasPiAPRS/commit/86060de7421b040b982fd58016af023d214d4028) style(aprs): organize imports and fix log message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T07:03:39+08:00*
- [d8a1613](https://github.com/HafiziRuslan/RasPiAPRS/commit/d8a161398df80814f28df1829ca5d54048ac0242) refactor(core): reorganize os info order and expand mode metadata *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-02T00:43:48+08:00*
- [a09186b](https://github.com/HafiziRuslan/RasPiAPRS/commit/a09186bac387249f4f34d86e6ca2c6b3631142bc) refactor(config): remove sleep config and hardcode interval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T21:19:14+08:00*
- [824a606](https://github.com/HafiziRuslan/RasPiAPRS/commit/824a606dfb244ef9d30527cc38dd50c3c751e7de) fix(timer): adjust position send interval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T10:18:45+08:00*
- [339d721](https://github.com/HafiziRuslan/RasPiAPRS/commit/339d721826bf9e2aac6cdc1d5f3f73470074271f) fix(aprs): enhance APRS error handling and logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T09:16:27+08:00*
- [68599c1](https://github.com/HafiziRuslan/RasPiAPRS/commit/68599c119a7ba38537a6452faff823a68fe92a44) fix(update): fix spelling of "environment" in log message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T06:59:43+08:00*

### 🚜 Refactor in beta14

- [5f3f08c](https://github.com/HafiziRuslan/RasPiAPRS/commit/5f3f08c2507e821896cba14e14ff21cf6400e778) refactor(distance): rename vars and clamp a *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-21T01:17:02+08:00*
- [fc0fb05](https://github.com/HafiziRuslan/RasPiAPRS/commit/fc0fb05cd2ff161eb491afb0b27e5504b58705a7) refactor(api): strip html tags from api responses *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-07T12:58:52+08:00*
- [685fa33](https://github.com/HafiziRuslan/RasPiAPRS/commit/685fa33034a7154432f2c038a7845a680dbcb2d0) refactor(main): simplify config get with default values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-07T00:10:18+08:00*
- [7607a00](https://github.com/HafiziRuslan/RasPiAPRS/commit/7607a00eee43a29387aa16beca493ce514a7361c) refactor(log): improve MMDVMHost config log messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-06T23:55:41+08:00*
- [f894fc7](https://github.com/HafiziRuslan/RasPiAPRS/commit/f894fc7eb7c1a9c0a2c2e780472bc00eb265ee91) refactor(logger): adjust logger and aprs logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T09:08:44+08:00*
- [50b035c](https://github.com/HafiziRuslan/RasPiAPRS/commit/50b035c57921a2e2a3eb21d2d6ae89f0526eb371) refactor(aprs): split callback and traffic logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T08:54:55+08:00*
- [c05cd2b](https://github.com/HafiziRuslan/RasPiAPRS/commit/c05cd2b26f943ccc97c17fe2954554029b112d0f) refactor(logging): rename log file to aprs_traffic.log *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T07:43:20+08:00*
- [751677a](https://github.com/HafiziRuslan/RasPiAPRS/commit/751677a6b47eeb348d5ca01f1573dd8f90934422) refactor(aprs): implement outbound queue for packet sending *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T08:37:35+08:00*
- [ad4899d](https://github.com/HafiziRuslan/RasPiAPRS/commit/ad4899ddfd5d60fad5b2ee46a1cf84a6e9f6078f) refactor(aprs): improve connection handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T08:18:09+08:00*
- [b0ec939](https://github.com/HafiziRuslan/RasPiAPRS/commit/b0ec93972e3e8a6d10f569df1e910805e37ff8df) refactor(main): improve event list formatting and add connection error handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T07:59:22+08:00*
- [c765abc](https://github.com/HafiziRuslan/RasPiAPRS/commit/c765abc6a069a3245d80d76574d605cc76f4d72e) refactor(config): enhance aprsis_servers handling and extend MMDVM config paths *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T07:11:29+08:00*

### 📚 Documentation in beta14

- [f6f0508](https://github.com/HafiziRuslan/RasPiAPRS/commit/f6f05082273e80edabffe107c4ecdda7c9dce2f6) docs(README): Update documentation for new APRS events *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-04T03:43:05+08:00*

### 🧪 Testing in beta14

- [f617b52](https://github.com/HafiziRuslan/RasPiAPRS/commit/f617b52129e8de6e2b6653e9ffa4a39b5ad7a371) chore(dependencies): Update dependencies to latest versions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-20T19:13:53+08:00*

### ⚙️ Miscellaneous Tasks in beta14

- [67fc257](https://github.com/HafiziRuslan/RasPiAPRS/commit/67fc2573b43b924896bc20ca0cd36d735a0c27c7) chore(sbom): update serial number and uv tool version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-04T03:43:59+08:00*
- [998254c](https://github.com/HafiziRuslan/RasPiAPRS/commit/998254c2e2a8e92b1a5da6c543b83b2a78f365d2) chore(config): Add new configuration options in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-08-04T03:42:48+08:00*
- [55ebcff](https://github.com/HafiziRuslan/RasPiAPRS/commit/55ebcff6f664e63d3ac59a8c1896a992a5073109) chore(pylock.toml): update aiohttp from 3.14.1 to 3.14.3 and certifi from 2026.6.17 to 2026.7.22 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-29T17:00:54+08:00*
- [bc942b3](https://github.com/HafiziRuslan/RasPiAPRS/commit/bc942b3af493bce82fa4d8ee18a2baf7af7e396b) chore(dependency): upgrade aiohappyeyeballs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-03T09:22:43+08:00*
- [f593222](https://github.com/HafiziRuslan/RasPiAPRS/commit/f593222692b232655e8baa148fa44db8e311ea45) chore(config): update serial number and uv version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T10:43:50+08:00*

---

## [beta13] - (2026-07-01T06:03:40+08:00)

- 41 commit(s) contributed to the release.
- 27 day(s) passed between releases.

### 🚀 Features in beta13

- [8d9cd0a](https://github.com/HafiziRuslan/RasPiAPRS/commit/8d9cd0a3042cbb1c7349362c575aaae0dbbd39e2) feat(aprsis): add default 't/m' filter to validate method *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T17:02:03+08:00*
- [0c4b1cf](https://github.com/HafiziRuslan/RasPiAPRS/commit/0c4b1cfb7e1b60bdf7114bff53daf44c29b86c4e) feat(aprs_sender): add send_header functionality *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T04:13:57+08:00*
- [7b74df4](https://github.com/HafiziRuslan/RasPiAPRS/commit/7b74df49b1b79b232d1f9b71cfd98c7b447a03bc) feat(main): add async context management to aprs sender *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:30:37+08:00*
- [5085d58](https://github.com/HafiziRuslan/RasPiAPRS/commit/5085d5837c44875d9e72224e11a390b9f37b9b2e) feat(main): enhance logging capabilities *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:26:07+08:00*
- [694ceec](https://github.com/HafiziRuslan/RasPiAPRS/commit/694ceec8fce692059dbc5aedc58956191822a459) feat(main): add async context manager support to messaging modules *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:22:19+08:00*
- [482b811](https://github.com/HafiziRuslan/RasPiAPRS/commit/482b8114362da300024db96f056c4ce30ea2662f) feat(signal): add Signal messaging support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T01:41:27+08:00*

### 🐛 Bug Fixes in beta13

- [aaa50a4](https://github.com/HafiziRuslan/RasPiAPRS/commit/aaa50a419783d0fa535b03c53d1f09f5f4d8fbf2) fix(auth): rename function `_get_tasks` to follow naming convention and remove async keyword *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T04:18:39+08:00*
- [1f76b13](https://github.com/HafiziRuslan/RasPiAPRS/commit/1f76b13889335c4345511d0802363bea1e398683) fix(auth): remove unnecessary 'OK' check in response validation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T03:07:40+08:00*
- [5b44f91](https://github.com/HafiziRuslan/RasPiAPRS/commit/5b44f91e3d0c742145eecd96b15a3760b8a8eb11) fix(auth): validate signal number format and clean invalid input *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:59:36+08:00*
- [a7f9943](https://github.com/HafiziRuslan/RasPiAPRS/commit/a7f99430b06ed8954b039ef30182918f2008b71b) fix(main): improve message encoding for WhatsApp and Signal APIs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:46:18+08:00*
- [c6a37e8](https://github.com/HafiziRuslan/RasPiAPRS/commit/c6a37e872d47af29606a16b16ceb8b7389ac20e1) fix(auth, data): remove unused import `wa_logger` and `sg_logger` from session initialization and cleanup routines *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T01:57:34+08:00*
- [ddd8357](https://github.com/HafiziRuslan/RasPiAPRS/commit/ddd835745f63cb2130e7acd843c6d2a3eb68d2a1) fix(auth, data): missing tuple in APRSSender *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T01:52:56+08:00*

### 💼 Other in beta13

- [03dc3ba](https://github.com/HafiziRuslan/RasPiAPRS/commit/03dc3ba1b75992e0fb181e32eafd929bf374301b) Clarify APRSMX_ENABLE comment in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-18T01:44:06+08:00*
- [ba8935f](https://github.com/HafiziRuslan/RasPiAPRS/commit/ba8935f49cd2fd28ba7516388f0f491d41995215) Update aprsmx link info *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-18T00:28:32+08:00*
- [c771dac](https://github.com/HafiziRuslan/RasPiAPRS/commit/c771dac4f599e521bf9a081437f84c260a7cc400) Add aprsmx_enabled configuration option *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-18T00:24:19+08:00*
- [3a32430](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a32430ac2cdc095ff096d7fbb7c5ba279ff024d) add aprsmx option *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-18T00:08:34+08:00*

### 🚜 Refactor in beta13

- [043e50a](https://github.com/HafiziRuslan/RasPiAPRS/commit/043e50ad9eae3d45b0577e7a24f956fbf634b072) refactor(code): update APRSThursday address and add APRSPHNet configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-13T01:32:55+08:00*
- [789fe60](https://github.com/HafiziRuslan/RasPiAPRS/commit/789fe60d50b8f41bcb4c42c055611072efad75ac) refactor(main.py): update uptime calculation to use seconds as minimum unit *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-10T13:41:42+08:00*
- [9072481](https://github.com/HafiziRuslan/RasPiAPRS/commit/90724818495b645550ac2074d2d61c72547e62a6) refactor(utilities): standardize timezone handling and simplify message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-07T22:50:33+08:00*
- [5e72488](https://github.com/HafiziRuslan/RasPiAPRS/commit/5e72488121f8ac166f45dc90fa20390a6806a132) refactor(send_packet): move sleep after sending payload *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-06T22:55:34+08:00*
- [a4cd12b](https://github.com/HafiziRuslan/RasPiAPRS/commit/a4cd12b7de2f7d29c61b3f39d95b61eae5ad9033) refactor(position): remove is_at_sea parameter preventing periodic position update *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-06T22:33:48+08:00*
- [2535d2d](https://github.com/HafiziRuslan/RasPiAPRS/commit/2535d2d20c4cce3df878367826ad0ec5add9eea0) refactor(connect): enhance error handling and resource cleanup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T17:20:35+08:00*
- [7615be1](https://github.com/HafiziRuslan/RasPiAPRS/commit/7615be138cd89a42e99133ec065041e7cf2130fb) refactor(main.py): simplify error handling and update function naming *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T04:26:32+08:00*
- [0aec357](https://github.com/HafiziRuslan/RasPiAPRS/commit/0aec357031df0276554a5f177adcc90ba61b43c6) refactor(server): improve code structure and readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T04:23:11+08:00*
- [37569fd](https://github.com/HafiziRuslan/RasPiAPRS/commit/37569fd214d0ae41c8c41f2dc93cfece6b84a7da) refactor(main): remove redundant connect call and reposition header_sent flag *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T04:06:18+08:00*
- [e2281f7](https://github.com/HafiziRuslan/RasPiAPRS/commit/e2281f7eef39d513fa7ee9b826371d8d96c9ed6a) refactor(core): make send_header conditional and add reconnection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T03:54:05+08:00*
- [65f616c](https://github.com/HafiziRuslan/RasPiAPRS/commit/65f616c966e39b57c798dadb66f100c1c5131014) refactor(main.sh): relocate copyright notice to runtime output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:12:00+08:00*
- [eb2715c](https://github.com/HafiziRuslan/RasPiAPRS/commit/eb2715c536666715968db2a652912c5baf8504aa) refactor: update api key naming convention *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T02:07:30+08:00*

### 📚 Documentation in beta13

- [652a3c2](https://github.com/HafiziRuslan/RasPiAPRS/commit/652a3c22e81c687b3738c9f3c0d974f7a655b3e8) docs(readme): restructure mirrors and alerts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T06:03:40+08:00*
- [3f0f50b](https://github.com/HafiziRuslan/RasPiAPRS/commit/3f0f50bb1538285e050e4726be795925f1629e2f) docs(README): add APRS-IS network documentation and optional event sections *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T03:36:49+08:00*

### 🧪 Testing in beta13

- [1da1d6c](https://github.com/HafiziRuslan/RasPiAPRS/commit/1da1d6ced9afa9c75d5de6bcdad7e2139a288eed) chore(sbom): update serialNumber and timestamp in CycloneDX SBOM *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T03:37:22+08:00*
- [a68a402](https://github.com/HafiziRuslan/RasPiAPRS/commit/a68a4028b03a66d9c6216ee213eab566953d2db4) chore(dependencies): update all dependencies to latest versions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-27T02:34:49+08:00*

### ⚙️ Miscellaneous Tasks in beta13

- [040e985](https://github.com/HafiziRuslan/RasPiAPRS/commit/040e9858a6ae12f65b4dcee2fd2656a76b375a93) chore(dependencies): bump humanize to 4.16.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-07-01T03:05:43+08:00*
- [a4efc2e](https://github.com/HafiziRuslan/RasPiAPRS/commit/a4efc2e944a4093d9a2aa7fca36a160aa31f994c) build(deps): bump certifi in the python group *by [@dependabot[bot]](https://github.com/dependabot[bot]) on 2026-06-24T00:15:00+08:00*
- [426dfdf](https://github.com/HafiziRuslan/RasPiAPRS/commit/426dfdfe8ee884e9a0d90dbb8216c3903e9baeec) remove build date from comment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-19T01:24:05+08:00*
- [4e629a3](https://github.com/HafiziRuslan/RasPiAPRS/commit/4e629a3d3aa79f262ee7f7e487fb85ef51845480) build(deps): bump anyio from 4.13.0 to 4.14.0 in the python group *by [@dependabot[bot]](https://github.com/dependabot[bot]) on 2026-06-17T00:15:45+08:00*
- [c4d6c51](https://github.com/HafiziRuslan/RasPiAPRS/commit/c4d6c5101c898b06e30060ee3f4c5f56de5440c4) build(pylock.toml): update python-telegram-bot version from 22.7 to 22.8 with new pypi package references *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-13T01:34:15+08:00*
- [08b0bda](https://github.com/HafiziRuslan/RasPiAPRS/commit/08b0bdaf60ac5d9c191929baab347cbd6afd8e63) chore(dependencies): bump aiohttp to 3.14.1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-10T13:44:19+08:00*
- [32935be](https://github.com/HafiziRuslan/RasPiAPRS/commit/32935be0ea50536ad0ffe85573d88260a5a2aa95) chore(release):bump version to 0.1b13- bump version to 0.1b13 in pyproject.toml, sbom.json, uv.lock *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-05T01:00:13+08:00*

---

## [beta12] - (2026-06-04T07:23:24+08:00)

- 30 commit(s) contributed to the release.
- 22 day(s) passed between releases.

### 🚀 Features in beta12

- [569c607](https://github.com/HafiziRuslan/RasPiAPRS/commit/569c6076fdb4f213b31d260060d02799b4a24bb6) feat(aprs):send header immediately on startup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-02T01:54:35+08:00*
- [89d2c09](https://github.com/HafiziRuslan/RasPiAPRS/commit/89d2c099a91ed1d3609bb735e8b7645a7b0e5b83) feat(service): improve service startup and restart behavior *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-19T18:46:18+08:00*
- [ae47bfc](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae47bfca4541b5a00aec36d0ce29711fe37f3995) feat(main): improve network traffic display and version update *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-19T18:18:03+08:00*

### 🐛 Bug Fixes in beta12

- [843a60c](https://github.com/HafiziRuslan/RasPiAPRS/commit/843a60cf89faa3fd6990eccbd67676abf1e01dd0) fix(auth): ensure ack payload uses correct sender and receiver callsigns *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-04T07:21:09+08:00*
- [fdcfbbd](https://github.com/HafiziRuslan/RasPiAPRS/commit/fdcfbbdb43e43ecbc8da984c6dfd233af7b7f8fa) fix(main): correct GPS satellite count condition *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-02T02:06:40+08:00*
- [033f527](https://github.com/HafiziRuslan/RasPiAPRS/commit/033f527fcc983066c985fcf451b1bd45151ac568) fix(main): disable immediate APRS header send on startup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-02T02:02:23+08:00*
- [e8c7273](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8c7273d06b9d4ef201609a9f3a60819a644ddb0) fix(auth, data): update should_send_position to include is_at_sea parameter for accurate position handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-30T18:14:45+08:00*
- [38b7da6](https://github.com/HafiziRuslan/RasPiAPRS/commit/38b7da6cf9c44a54042b46064c5e418eaccc745b) fix(auth): upgrade idna to 3.17 for enhanced security and compatibility *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-30T17:46:03+08:00*
- [6bd83c4](https://github.com/HafiziRuslan/RasPiAPRS/commit/6bd83c4b21c939632b2af40772e5b8d11095b33d) fix(APRS): improve connection handling and error recovery *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-30T17:44:20+08:00*
- [4c35bf7](https://github.com/HafiziRuslan/RasPiAPRS/commit/4c35bf7938ac2d06f3ff3c66df3d7412c0c3246b) fix(main): correct timezone replacement in build date formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-26T12:01:20+08:00*
- [f94ac51](https://github.com/HafiziRuslan/RasPiAPRS/commit/f94ac51e0ca461afc8415f0126c61f2562ba8af2) fix(metrics): improve storage used calculation to sum across all disk partitions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-23T22:19:13+08:00*
- [e9168b8](https://github.com/HafiziRuslan/RasPiAPRS/commit/e9168b84c84ac5fff5295404372d5cb4b2538b43) fix(msg): skip ack when station already in path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-23T00:44:29+08:00*
- [24177c9](https://github.com/HafiziRuslan/RasPiAPRS/commit/24177c9070f9dc3f9cba456d52c204eea1822a11) fix(deps): update yarl to 1.24.2 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-20T13:18:44+08:00*
- [1f0a76a](https://github.com/HafiziRuslan/RasPiAPRS/commit/1f0a76a54323b1364394a4c710361cd3498bc6ba) fix(main): correct app name splitting character *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-19T01:01:34+08:00*
- [68bca47](https://github.com/HafiziRuslan/RasPiAPRS/commit/68bca473833c7c30cdb9906f9af28ba63879a0d5) fix(raspiaprs): update service dependency to network-online.target *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T18:42:13+08:00*
- [b126b78](https://github.com/HafiziRuslan/RasPiAPRS/commit/b126b780d26c2369937769b43e640e3f7375b481) fix(raspiaprs.service): added SIGINT signal handling for graceful shutdown *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T18:35:34+08:00*
- [288ef6e](https://github.com/HafiziRuslan/RasPiAPRS/commit/288ef6eff3bc8e9c154b795798c800da6c70003b) fix(auth): implement retry logic for Telegram API calls with exponential backoff *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T16:31:20+08:00*

### 🚜 Refactor in beta12

- [6bbd063](https://github.com/HafiziRuslan/RasPiAPRS/commit/6bbd0633642255c4946e4272687964293bcaf7bb) refactor(pylock.toml): upgrade aiohttp from 3.13.5 to 3.14.0 with new wheel versions for android, ios, and macosx platforms *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-04T07:23:24+08:00*
- [7f50145](https://github.com/HafiziRuslan/RasPiAPRS/commit/7f50145bce350d722cb585ca16d26337969b792f) refactor(main): drop null check, improve reconnection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-02T01:41:23+08:00*
- [c7d20b2](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7d20b2c74b1ecdb44d56290f79cfd10046a843a) refactor(config): update gps file path to lib directory *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-30T17:36:50+08:00*
- [ac415ec](https://github.com/HafiziRuslan/RasPiAPRS/commit/ac415ecd2651376fead24bb4b4e9162f96d484d0) refactor(utils): remove unnecessary colons from status messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-28T16:57:01+08:00*
- [b3ae730](https://github.com/HafiziRuslan/RasPiAPRS/commit/b3ae73082c78aac9d4e028e17c55d103360fdbf2) refactor(msg_sequences): replace single sequence with per-source/addrcall persistent storage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-19T00:42:28+08:00*
- [d2788ae](https://github.com/HafiziRuslan/RasPiAPRS/commit/d2788aed36002322842603c21fde3c86fafcda0e) refactor(main): remove unused timezone handling and simplify build_date calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T18:28:53+08:00*

### 📚 Documentation in beta12

- [93aaf2e](https://github.com/HafiziRuslan/RasPiAPRS/commit/93aaf2e47f08f10b8c386d45387e9111b3bd1cd3) docs(README): add emojis and formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T16:17:06+08:00*

### ⚙️ Miscellaneous Tasks in beta12

- [b9a2129](https://github.com/HafiziRuslan/RasPiAPRS/commit/b9a212902ba6cfc7ce425ca6371f3e1edb423139) chore(): remove unused UnknownFormat import *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-02T01:56:23+08:00*
- [b9a9fdd](https://github.com/HafiziRuslan/RasPiAPRS/commit/b9a9fdd4c7136aa0e679b01fc2233c6fdbfb3b63) chore(bom): update serial number and timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-06-02T01:38:03+08:00*
- [bf36daf](https://github.com/HafiziRuslan/RasPiAPRS/commit/bf36daf92070f908fca9bb500c2dca271863b447) build(deps): update package versions for aiohappyeyeballs, certifi, and idna *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-23T22:23:03+08:00*
- [f476a5a](https://github.com/HafiziRuslan/RasPiAPRS/commit/f476a5a20c2fe21ffe7a4b001fd7498f779d5a12) chore(raspiaprs): reduce service startup delay and restart interval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-20T15:40:25+08:00*
- [e74c8e1](https://github.com/HafiziRuslan/RasPiAPRS/commit/e74c8e1247a5ca6ff1c2dd3e682f9826e190e787) build(system): add RasPiAPRS systemd service configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T16:23:12+08:00*
- [83ddbef](https://github.com/HafiziRuslan/RasPiAPRS/commit/83ddbef294e034f3479481a769f58a6938869092) chore(version): bump to 0.1b12 and update deps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T15:57:09+08:00*

---

## [beta11] - (2026-05-13T01:10:27+08:00)

- 16 commit(s) contributed to the release.
- 20 day(s) passed between releases.

### 🐛 Bug Fixes in beta11

- [709d6a1](https://github.com/HafiziRuslan/RasPiAPRS/commit/709d6a1e126309afaa97e869ff8b315acf632f6b) fix (symbol): Resolve symbol error during smartbeaconing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-07T07:26:56+08:00*
- [e74b85d](https://github.com/HafiziRuslan/RasPiAPRS/commit/e74b85d129b70a2889309feacc29f0345f06aacb) docs(ANSRVR): add DMR looping advisory PDF *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-28T22:39:33+08:00*
- [bf2f4c1](https://github.com/HafiziRuslan/RasPiAPRS/commit/bf2f4c1f77d85842c9e7b17e6fe266c8a8954565) fix(navigation):adjust distance threshold and add health check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-27T23:48:22+08:00*
- [a1793ef](https://github.com/HafiziRuslan/RasPiAPRS/commit/a1793ef39264dd67d17459585351512e67a598e3) fix(main): add blocked sender validation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-26T23:44:31+08:00*

### 🚜 Refactor in beta11

- [effe809](https://github.com/HafiziRuslan/RasPiAPRS/commit/effe809d4c60f14311246e43f0732c29dcc18d33) refactor(code): adjust imports and history window for memory efficiency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T01:10:27+08:00*
- [dd1f72a](https://github.com/HafiziRuslan/RasPiAPRS/commit/dd1f72abe406700ec90b0cd260d900f0352e068c) refactor(session): reorder gps coordinate retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-06T01:47:18+08:00*
- [229b3ad](https://github.com/HafiziRuslan/RasPiAPRS/commit/229b3ad649e4c4b80b2a5bcdfdb13e60a7608bef) refactor(dependencies): update certifi and idna packages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-22T22:05:06+08:00*

### ⚙️ Miscellaneous Tasks in beta11

- [b82fab0](https://github.com/HafiziRuslan/RasPiAPRS/commit/b82fab0ec0e3bf15caf90a5992fb1d9372a78f8c) chore(dependencies): bump idna and propcache versions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-13T00:56:19+08:00*
- [17a4914](https://github.com/HafiziRuslan/RasPiAPRS/commit/17a491407580cff062ee7581d17ad8f7ee51156c) chore(bom): bump uv version and timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-07T06:23:47+08:00*
- [0270671](https://github.com/HafiziRuslan/RasPiAPRS/commit/0270671af406ee18396e3090187a380ffa4e360f) build(sbom): update SBOM with new tool version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-06T13:49:05+08:00*
- [a85fb6a](https://github.com/HafiziRuslan/RasPiAPRS/commit/a85fb6a6b54c35b86dd6c39049a8dda0a14881b1) build(sbom): update SBOM metadata and tool version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-05-06T01:41:42+08:00*
- [10afa51](https://github.com/HafiziRuslan/RasPiAPRS/commit/10afa5137ff00279bd110e59d055e4cb726d7e1d) build(deps): bump actions/github-script from 8 to 9 *by [@dependabot[bot]](https://github.com/dependabot[bot]) on 2026-05-01T00:18:33+08:00*
- [f885ed3](https://github.com/HafiziRuslan/RasPiAPRS/commit/f885ed3f4d3bdea5d3483fc47bd97d450b999145) chore(sbom): update serial number, timestamp, and tool version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-28T18:05:05+08:00*
- [f85184d](https://github.com/HafiziRuslan/RasPiAPRS/commit/f85184df8e14e3d1515a33fdf75e562405efeab4) chore(dependencies): update idna to 3.13 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-26T23:42:29+08:00*
- [594e70d](https://github.com/HafiziRuslan/RasPiAPRS/commit/594e70daa213ec10bab63df925102234f5e50c53) chore(project): bump version to 0.1b11 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-22T22:05:37+08:00*

---

## [beta10] - (2026-04-22T22:01:10+08:00)

- 40 commit(s) contributed to the release.
- 24 day(s) passed between releases.

### 🚀 Features in beta10

- [54421a0](https://github.com/HafiziRuslan/RasPiAPRS/commit/54421a0c1dd7349a672c1288323854ce4723aa31) feat(main): add timezone support for build date parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T02:48:59+08:00*
- [941e6b0](https://github.com/HafiziRuslan/RasPiAPRS/commit/941e6b028bec5acf5a75c558e86d1471ad5d0ba2) feat(utils): add tracking key helper function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-14T16:55:33+08:00*
- [dd2f6cf](https://github.com/HafiziRuslan/RasPiAPRS/commit/dd2f6cf7138a30a75ff05152201078f78699068c) feat(aprs): improve send_all logic to track sent messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T09:02:59+08:00*
- [f2c6642](https://github.com/HafiziRuslan/RasPiAPRS/commit/f2c6642b69e58b7461186aa5eb9edaeedc34324d) refactor(main): consolidate message sequences *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T06:59:15+08:00*
- [ac6c891](https://github.com/HafiziRuslan/RasPiAPRS/commit/ac6c891f236cb9f2e984e521f0256752133fef21) feat(troubleshoot): add whatsapp validation and update system checks *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T05:29:39+08:00*
- [344a005](https://github.com/HafiziRuslan/RasPiAPRS/commit/344a005f37170d17166c07ddbdf5089e7bc91016) feat(config, aprs): add whatsapp support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T05:11:08+08:00*

### 🐛 Bug Fixes in beta10

- [cb63ff0](https://github.com/HafiziRuslan/RasPiAPRS/commit/cb63ff016e82d6a256c0a7118c7f01902918b719) refactor(main.py): simplify string formatting in telemetry and status messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T00:31:07+08:00*
- [761391a](https://github.com/HafiziRuslan/RasPiAPRS/commit/761391aaee251774bcf650c9d95ccded4371dc8e) fix(main): correct APRS message display format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T00:27:02+08:00*
- [dd6bbf6](https://github.com/HafiziRuslan/RasPiAPRS/commit/dd6bbf63813a20eba653050b24177ef9b51a92ac) refactor: standardize message formatting across APRS clients *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-14T16:18:17+08:00*
- [4bdd02e](https://github.com/HafiziRuslan/RasPiAPRS/commit/4bdd02efca05cee1d015c8a1dcde2c8eb03473a5) refactor(validate): add pattern matching for callsign filters *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T08:07:25+08:00*
- [d85c4da](https://github.com/HafiziRuslan/RasPiAPRS/commit/d85c4dab36bfaa457bbb4f7ba4c11ad757e1aff9) refactor(server): enhance APRS message handling and error resilience *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T08:02:04+08:00*
- [c1af961](https://github.com/HafiziRuslan/RasPiAPRS/commit/c1af961f8e65fe4ef64a6ff8f40c98b0ef5ae090) fix(whatsapp): correct asterisk escaping in WhatsApp messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T07:07:25+08:00*
- [35a81d7](https://github.com/HafiziRuslan/RasPiAPRS/commit/35a81d733ba0435aa9938a659b589ec6dca8b00b) fix(aprs): update consumer callback and execution *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T07:43:07+08:00*

### 🚜 Refactor in beta10

- [e940c82](https://github.com/HafiziRuslan/RasPiAPRS/commit/e940c827422b8b28501847e4da8d9618a4b5e34a) refactor(github/cliff.toml): optimize JSON structure for clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-22T22:00:26+08:00*
- [f7b5022](https://github.com/HafiziRuslan/RasPiAPRS/commit/f7b502211c14c6cf98b0ba69744a1b8978f95e0e) refactor(msg): simplify path_str using from_call *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-21T17:50:34+08:00*
- [1fde61a](https://github.com/HafiziRuslan/RasPiAPRS/commit/1fde61a1bccdf3181cfe6ec5dd54eebcd7c4fa53) refactor(main): update telegram logger parameter from topic_id to tid *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T11:43:34+08:00*
- [5055db2](https://github.com/HafiziRuslan/RasPiAPRS/commit/5055db2719acd99c7e221fc01c75181a630b8ab9) refactor(config): rename Telegram variables to constant naming convention *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T01:00:26+08:00*
- [c4b1ebf](https://github.com/HafiziRuslan/RasPiAPRS/commit/c4b1ebfcbd97a5c4239d902c95e4c05f4028c137) refactor(telegram): simplify message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-14T23:28:23+08:00*
- [4f90e84](https://github.com/HafiziRuslan/RasPiAPRS/commit/4f90e84e6297b3d75c1d650305792be45666e963) refactor(core): improve env handling and message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-14T16:00:57+08:00*
- [5a300d9](https://github.com/HafiziRuslan/RasPiAPRS/commit/5a300d92d769305463a294e15fd5a591c4fd2a62) refactor(main): remove degree symbol from telemetry message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T08:52:40+08:00*
- [f38a9e7](https://github.com/HafiziRuslan/RasPiAPRS/commit/f38a9e7a36c6c3d0666863c46da8dc780d99f578) refactor(main): tidy message & telemetry formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T08:34:46+08:00*
- [d49a203](https://github.com/HafiziRuslan/RasPiAPRS/commit/d49a203d21846944054393213ada88314a7ec630) refactor(main): move timestamp utils and connection logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T07:21:41+08:00*
- [43e547f](https://github.com/HafiziRuslan/RasPiAPRS/commit/43e547fbea2f95d8f0dbfccc0d7387976b522e80) refactor aprs packet handler logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T06:42:22+08:00*
- [600361d](https://github.com/HafiziRuslan/RasPiAPRS/commit/600361d75ffb04f2e8c24ed57f962ae20f1e3eb1) refactor(main): extract release version from string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T05:49:14+08:00*
- [6b91341](https://github.com/HafiziRuslan/RasPiAPRS/commit/6b9134183df743913923da141bc3e09c6370978a) refactor(aprs): move consumer to separate process *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T08:00:27+08:00*

### 📚 Documentation in beta10

- [5ed21a6](https://github.com/HafiziRuslan/RasPiAPRS/commit/5ed21a6365fede97bb9033100bbb031a6c3c7834) chore(.env): set APRS_SSID to 0 for base station *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-22T22:01:10+08:00*
- [c217a8e](https://github.com/HafiziRuslan/RasPiAPRS/commit/c217a8edc643787a9dc79ddf61daaa598d75373c) docs(config): add missing configuration comments *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-21T17:59:09+08:00*
- [5ddcd11](https://github.com/HafiziRuslan/RasPiAPRS/commit/5ddcd11324ff0af6411f3821f5930365c785eff3) docs(README): add WhatsApp support to remote alerts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T05:31:41+08:00*
- [9edbe6d](https://github.com/HafiziRuslan/RasPiAPRS/commit/9edbe6d792456ba3585947cdc05f96d7bd4ac566) docs(env): update env comment for whatsapp format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T05:14:30+08:00*
- [124945a](https://github.com/HafiziRuslan/RasPiAPRS/commit/124945adb8d0d541b3a2a0e1a00a2016b24a7497) docs(RasPiAPRS): update project description and keywords *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-06T16:59:47+08:00*

### 🎨 Styling in beta10

- [122858a](https://github.com/HafiziRuslan/RasPiAPRS/commit/122858a1f512e68fd4cf3e571b37e804ebfe52f2) style(core): format sequence number and message structure *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T12:55:17+08:00*

### 🧪 Testing in beta10

- [4cb280b](https://github.com/HafiziRuslan/RasPiAPRS/commit/4cb280beafa4a8cdee6ce65a85367d2485460514) test(send_all): reorder operations for better tracking accuracy *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-14T16:45:27+08:00*

### ⚙️ Miscellaneous Tasks in beta10

- [abf93f3](https://github.com/HafiziRuslan/RasPiAPRS/commit/abf93f3e7950c11bfca8b0238545319710b4dd62) chore(github): update cliff release notes logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-22T21:20:14+08:00*
- [1d00233](https://github.com/HafiziRuslan/RasPiAPRS/commit/1d002339e2b15e8310a9d9fb85ebaa63a8d524ce) build(sbom): update software bill of materials *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-21T17:29:35+08:00*
- [03d7ef3](https://github.com/HafiziRuslan/RasPiAPRS/commit/03d7ef325720cb4bb5a281593c68267f600033ec) chore(logging): update log max size from bytes to size units *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-15T13:02:44+08:00*
- [7c2d377](https://github.com/HafiziRuslan/RasPiAPRS/commit/7c2d377864cd141c50981b497cf92d5f66b6f4e7) chore(sbom): update serial number and timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-14T15:34:44+08:00*
- [5bd779c](https://github.com/HafiziRuslan/RasPiAPRS/commit/5bd779c660f4a3df6fb3625afe33fcfec9ef9b6c) chore(troubleshoot): add uv to dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-07T05:30:24+08:00*
- [9e223b5](https://github.com/HafiziRuslan/RasPiAPRS/commit/9e223b555516ef53e20db0b6dea0f6b239e9b1ec) build(deps): update aiohttp to version 3.13.5 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-04-06T17:05:06+08:00*
- [b6181f7](https://github.com/HafiziRuslan/RasPiAPRS/commit/b6181f78146d03cc84b06613922b2ff9618a29bb) chore(main): disable aprs consumer task *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T07:51:11+08:00*
- [951b205](https://github.com/HafiziRuslan/RasPiAPRS/commit/951b2057669bc6ab44135f78470362a2635da058) chore(version): bump version to 0.1b10 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T07:39:26+08:00*

---

## [beta9] - (2026-03-30T07:30:59+08:00)

- 37 commit(s) contributed to the release.
- 6 day(s) passed between releases.

### 🚀 Features in beta9

- [fedc4ad](https://github.com/HafiziRuslan/RasPiAPRS/commit/fedc4ad8a553c07fc7d76090044aa8609cba7b59) feat(server): add APRS-IS consumer background processing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T07:02:11+08:00*
- [b251795](https://github.com/HafiziRuslan/RasPiAPRS/commit/b2517952d7263569669daf42dab5c1e0608df24c) feat(aprs): add support for APRS message processing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T05:21:38+08:00*
- [450acf9](https://github.com/HafiziRuslan/RasPiAPRS/commit/450acf93e1f23a66dea5247203967c16db20b677) feat(aprs): update APRS-IS configuration and filter handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T02:32:50+08:00*
- [49e787c](https://github.com/HafiziRuslan/RasPiAPRS/commit/49e787c3f9bd3786cc10068d5249ed41790fe299) feat(monitor): improve memory usage tracking and kernel version formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T10:39:14+08:00*
- [fe98100](https://github.com/HafiziRuslan/RasPiAPRS/commit/fe98100fb4ae6a7dd5da5b54377d2cf690baaaa3) feat(anyio): update anyio to 4.13.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-25T10:34:54+08:00*
- [55e1aa0](https://github.com/HafiziRuslan/RasPiAPRS/commit/55e1aa006b4242946351488bbef2326a2f70ecb5) docs(readme): enhance readme with visual improvements and additional information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-25T07:40:01+08:00*

### 🐛 Bug Fixes in beta9

- [84a9388](https://github.com/HafiziRuslan/RasPiAPRS/commit/84a9388953df8c630b325984e9f4b00f9ddffbfa) fix(consumer): change APRS consumer to blocking mode and wrap in lambda *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T07:30:59+08:00*
- [8e0aafd](https://github.com/HafiziRuslan/RasPiAPRS/commit/8e0aafd34dee564af9d3aff6fe9f22882c06549f) fix(aprs): fix run_in_executor call with keyword argument *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T05:45:35+08:00*
- [c1f15a5](https://github.com/HafiziRuslan/RasPiAPRS/commit/c1f15a534fac3d1a242772d63fe0de0ca9c0cb4d) fix(main): fix output formatting by adding spaces *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-28T19:26:01+08:00*
- [e014eeb](https://github.com/HafiziRuslan/RasPiAPRS/commit/e014eeb3263924d67dcd76a136974482751a497c) fix(telegram): send location update before log message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T12:24:07+08:00*
- [ca16913](https://github.com/HafiziRuslan/RasPiAPRS/commit/ca1691377cfeb7227bce2ba3a5c8ee557a711380) fix(kernel): normalize machine architecture in kernel version string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T12:17:55+08:00*
- [c5fa372](https://github.com/HafiziRuslan/RasPiAPRS/commit/c5fa372ee8c7b9ac33760218267044021ae42ef2) fix(system): fix system info string construction and release format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T11:40:38+08:00*

### 🚜 Refactor in beta9

- [b2508d5](https://github.com/HafiziRuslan/RasPiAPRS/commit/b2508d5651a57edf924f73b30bf2a7e62b3c7098) refactor(ais): update consumer parameters for non-blocking and immortal behavior *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T07:12:44+08:00*
- [f9c17a1](https://github.com/HafiziRuslan/RasPiAPRS/commit/f9c17a184c117decbe66dff11216d2b10240ef7a) refactor(filter): refactor aprs-is filter construction logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T06:52:44+08:00*
- [11942e1](https://github.com/HafiziRuslan/RasPiAPRS/commit/11942e163a897295b4f08051d21b4a7c74f6e8a2) refactor(data): Enhance APRS packet processing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T06:24:58+08:00*
- [46445ef](https://github.com/HafiziRuslan/RasPiAPRS/commit/46445ef759fee6250ac3a27ef5bbe992c4d1ec8b) refactor(connect): optimize connection logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T05:58:11+08:00*
- [27eb214](https://github.com/HafiziRuslan/RasPiAPRS/commit/27eb2148cde2703ec9dae9ff0b9f308b6559da48) refactor(aprs-is): improve connection handling with retries and error logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T04:08:37+08:00*
- [2b94866](https://github.com/HafiziRuslan/RasPiAPRS/commit/2b94866752a11cc5c84c2c7bbeb884b94bab4b10) refactor(main.py):optimize task scheduling and message handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T03:55:35+08:00*
- [15c312a](https://github.com/HafiziRuslan/RasPiAPRS/commit/15c312abe706d97bdc049f354ecf9989d77ab984) refactor(env): update .env.sample with improved comments and formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T03:45:26+08:00*
- [b2802e7](https://github.com/HafiziRuslan/RasPiAPRS/commit/b2802e741abf66b9bbae70734e8e1fc8e47bfe86) refactor(main): simplify aprslib.IS initialization *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T03:32:28+08:00*
- [3dfdca4](https://github.com/HafiziRuslan/RasPiAPRS/commit/3dfdca431ca04863f87b2687537b5a6e6746e56b) refactor(APRSConverter): simplify APRS coordinate conversions using aprslib.util *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T03:08:05+08:00*
- [3562d27](https://github.com/HafiziRuslan/RasPiAPRS/commit/3562d2726e06dfbf580d3d14870aff4ad41ebf2a) refactor(Config): simplify Config class fields and logging setup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-29T22:17:47+08:00*
- [bc53f02](https://github.com/HafiziRuslan/RasPiAPRS/commit/bc53f022b48a889162b917f842bcfacf32f622d6) refactor(server): rename server, port, and passcode variables for clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-29T21:07:33+08:00*
- [82a59cf](https://github.com/HafiziRuslan/RasPiAPRS/commit/82a59cf98dddaeb844cc16d0549d2a57ebb69276) refactor(config): improve mmdvmhost handling and phg calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-29T21:03:49+08:00*
- [b1c0edb](https://github.com/HafiziRuslan/RasPiAPRS/commit/b1c0edb74b8a2dcf99916e57324498033a8acb9a) refactor(os): use platform for OS info *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-29T20:12:20+08:00*
- [1ff9f86](https://github.com/HafiziRuslan/RasPiAPRS/commit/1ff9f8691bba15c281a02e4082f63f77b046a85b) refactor(build): update uv version to 0.11.2 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-28T06:26:28+08:00*
- [c58517f](https://github.com/HafiziRuslan/RasPiAPRS/commit/c58517f346d1403f57435c549fd990d9d9fe9f88) refactor(msg): improve tg_logger formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-28T05:19:17+08:00*
- [ebb3f56](https://github.com/HafiziRuslan/RasPiAPRS/commit/ebb3f569c823a318fc64a8708c1c4b90a9373b0a) refactor(os_info): optimize kernel version parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T13:05:56+08:00*
- [3cf590b](https://github.com/HafiziRuslan/RasPiAPRS/commit/3cf590b3c092a01d64b3d532d3e97c79e7cdf5b6) refactor(uptime): simplify time unit replacement with regex *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T10:20:38+08:00*
- [16274ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/16274ffcaaa48591e37e481f5248de1150e12432) docs(README): reorganize README structure and update requirements *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-27T06:33:30+08:00*
- [7799095](https://github.com/HafiziRuslan/RasPiAPRS/commit/7799095dabad4e4af8ed791a923d4741bf531aa3) refactor(github): optimize configurations *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-25T10:34:23+08:00*
- [80d6903](https://github.com/HafiziRuslan/RasPiAPRS/commit/80d69037e119f195374ac9766fe624623577c6fe) refactor(ext): optimize direction calculation and formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-24T21:18:00+08:00*
- [d345dc9](https://github.com/HafiziRuslan/RasPiAPRS/commit/d345dc99705b55ebe8f7b29c87657a295cba0b80) refactor(license): update license to GPL-3.0-or-later *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-24T20:05:26+08:00*

### 📚 Documentation in beta9

- [ce5ab86](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce5ab86a70abea8082dc784a1f48913dd34a049a) docs(readme): add aprs-is filtering note and move example *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-30T02:49:50+08:00*
- [d6ec728](https://github.com/HafiziRuslan/RasPiAPRS/commit/d6ec72862565cf8fbae343bbd8745b4104e4aaff) docs(sbom): update sbom.json serial number and uv version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-25T13:23:17+08:00*

### ⚙️ Miscellaneous Tasks in beta9

- [fc06261](https://github.com/HafiziRuslan/RasPiAPRS/commit/fc062612259117fc70f33294f9c54cb57151ffe7) chore(dependencies):upgrade aiohttp to 3.13.4 and add new packages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-29T19:44:46+08:00*
- [bad254a](https://github.com/HafiziRuslan/RasPiAPRS/commit/bad254ad2f5a2ab3dad7d4e4a1cd29f80052618b) chore(config): disable additional sender in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-29T19:42:22+08:00*

---

## [beta8] - (2026-03-24T01:30:37+08:00)

- 201 commit(s) contributed to the release.
- 27 day(s) passed between releases.

### 🚀 Features in beta8

- [c615bf3](https://github.com/HafiziRuslan/RasPiAPRS/commit/c615bf3da4691c13c0660d07317725bb0ef0a229) fix(gpsd): increase socket and client timeout to 10 seconds *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-24T01:30:37+08:00*
- [a2478e2](https://github.com/HafiziRuslan/RasPiAPRS/commit/a2478e20b91b583c80cfc7adadea182254336d70) feat(main): improve PHG encoding/decoding functionality *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-24T00:27:15+08:00*
- [4ec088a](https://github.com/HafiziRuslan/RasPiAPRS/commit/4ec088af8b0bfef25affe1eb42cc4575cb958040) feat(config): add PHG configuration parameters *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T10:41:35+08:00*
- [60dd331](https://github.com/HafiziRuslan/RasPiAPRS/commit/60dd3310aea24aff700b813adf6b9738deecb0d8) feat(ext): add phg code calculation and data integration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T08:03:02+08:00*
- [7c2ef89](https://github.com/HafiziRuslan/RasPiAPRS/commit/7c2ef8920c151045bd2f829a0c6b27450558e2e3) feat(gps): add GPS time parsing method and update time handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:58:43+08:00*
- [9b64268](https://github.com/HafiziRuslan/RasPiAPRS/commit/9b642687acbcb4491c670f507716096099449e05) feat(gpsd): improve polling logic and add comprehensive test suite *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T03:44:56+08:00*
- [db9c4a0](https://github.com/HafiziRuslan/RasPiAPRS/commit/db9c4a0544937f24f8a69b1a6c87c7b9d9a581f0) feat(gpsd): add unix socket support and improve data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T03:32:36+08:00*
- [f9011fc](https://github.com/HafiziRuslan/RasPiAPRS/commit/f9011fcf2d876707c7d907fe617661eb2e24eb9d) feat(gpsd): add support for GPSD socket connection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-22T00:20:07+08:00*
- [1503a38](https://github.com/HafiziRuslan/RasPiAPRS/commit/1503a38530732a14870de4db1ad2d540b940c7b9) feat(smartbeaconing): integrate symbol handling into smartbeaconing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-21T03:35:38+08:00*
- [22bab8d](https://github.com/HafiziRuslan/RasPiAPRS/commit/22bab8d1dafab9defd6561b2f948e2aa862a88a3) feat(aprspos): enhance smartbeaconing speed formatting and logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-21T03:08:47+08:00*
- [a591fbf](https://github.com/HafiziRuslan/RasPiAPRS/commit/a591fbf9c3f2167e1f0e57584e2c70a7089da3a7) chore(dependencies): update attrs to 26.1.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-20T10:00:35+08:00*
- [ef38656](https://github.com/HafiziRuslan/RasPiAPRS/commit/ef38656554ab57aa8abe0b778daf2976f3ec9714) feat(payment): add stripe funding option *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-19T22:59:13+08:00*
- [2726984](https://github.com/HafiziRuslan/RasPiAPRS/commit/27269847d9f2411c034def8c55defc22fb4120cf) feat(get_loc_and_sat): add time-based GPS/SAT fix update *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-17T03:20:28+08:00*
- [6361303](https://github.com/HafiziRuslan/RasPiAPRS/commit/636130399eb44978aec61956e15ff345a4871c17) feat(docs): add sponsorship badges to readme *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T21:38:10+08:00*
- [16b2bb5](https://github.com/HafiziRuslan/RasPiAPRS/commit/16b2bb517b223ac3a141b19e08fac0ebb62307cb) feat(ci): ignore GitHub folder in Telegram workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T18:43:34+08:00*
- [485d196](https://github.com/HafiziRuslan/RasPiAPRS/commit/485d196f94b9cc11407436fe9f7c04bbb7f96d0f) feat(notifications): update Telegram workflow to send push notifications with commit list *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T18:42:04+08:00*
- [6b91136](https://github.com/HafiziRuslan/RasPiAPRS/commit/6b91136b48ae549cf5b426ca97c52b62da339ae2) feat(beaconing): add stop_time handling for movement detection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T18:22:13+08:00*
- [e82f20b](https://github.com/HafiziRuslan/RasPiAPRS/commit/e82f20b71ffc71f6df322ed8b0d12352f6c96a3e) feat(sender): extend delay between messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T10:06:12+08:00*
- [04d0ddd](https://github.com/HafiziRuslan/RasPiAPRS/commit/04d0ddda2adb45111a760baff0c26352d41ac5bd) feat(config): add new APRS event types and improve SSID validation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T09:48:32+08:00*
- [e837c9e](https://github.com/HafiziRuslan/RasPiAPRS/commit/e837c9ed005d612a912bd371ad5a660c27c625c3) feat(gpsd): add debug logging for GPS data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T06:51:59+08:00*
- [633440f](https://github.com/HafiziRuslan/RasPiAPRS/commit/633440f0582dcfc1c86ab58c3bd5a3ed57eca4f1) feat(notifications): improve Telegram commit notification format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T04:37:52+08:00*
- [57ebde3](https://github.com/HafiziRuslan/RasPiAPRS/commit/57ebde3b2a0d45e50cfe7b1a60752a60c2df5780) feat(gps): optimize GPS data processing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T03:41:34+08:00*
- [bb140ba](https://github.com/HafiziRuslan/RasPiAPRS/commit/bb140ba8190ccf69b02309ed547b6e2d0ace35dd) feat(telegram): shorten commit SHA in workflow messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T03:31:56+08:00*
- [2e3335d](https://github.com/HafiziRuslan/RasPiAPRS/commit/2e3335dae598fd4096e9b622bd23c8f255df92a1) feat(ci): add read permission for workflow contents *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T00:12:32+08:00*
- [6f7f93a](https://github.com/HafiziRuslan/RasPiAPRS/commit/6f7f93afa7bfc56216a5c0360d0a37a23a6c7b96) feat(telegram): update workflow to send commit messages on workflow completion *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T00:05:38+08:00*
- [656c018](https://github.com/HafiziRuslan/RasPiAPRS/commit/656c0187e62d4ae7f38f30d87f7a1ee2ea3eb86d) feat(telegram): add line breaks to commit message in Telegram notification *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T22:07:01+08:00*
- [7924edb](https://github.com/HafiziRuslan/RasPiAPRS/commit/7924edb4b43c33538cda411b117020c10d47e85a) feat(logging): add additional library loggers to warning level filtering *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T01:21:35+08:00*
- [0a6c5c2](https://github.com/HafiziRuslan/RasPiAPRS/commit/0a6c5c2bc3ef1ed2680e334b30d419b6887b7ab5) feat(logging): add log file prefix for better sorting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T21:46:44+08:00*
- [fe37472](https://github.com/HafiziRuslan/RasPiAPRS/commit/fe37472fa03a59307334abd660be175f322d4cae) feat(logging): add debug log for gps data, increase sleep to 1s *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T21:41:47+08:00*
- [3dcb654](https://github.com/HafiziRuslan/RasPiAPRS/commit/3dcb654bbeebd566001f8defb288dcfafae157af) feat(GPSHandler): restructure GPS data handling with background polling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T21:29:59+08:00*
- [c4a8fc8](https://github.com/HafiziRuslan/RasPiAPRS/commit/c4a8fc8d5f0c24658d940d3c1b61ab592a5b99b6) feat(logging): add configurable logging system *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T20:25:17+08:00*
- [2afe1cb](https://github.com/HafiziRuslan/RasPiAPRS/commit/2afe1cb5d3c0174f7bfd2bcdca52b91ad6d26ccd) feat(gps): restructure GPS data handling and add satellite information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T18:40:40+08:00*
- [d764bcf](https://github.com/HafiziRuslan/RasPiAPRS/commit/d764bcf86b674003c08624594edd63bd6ac78d21) feat(message): improve message formatting for better readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T17:51:20+08:00*
- [320e2ea](https://github.com/HafiziRuslan/RasPiAPRS/commit/320e2ea3480b9d32975d9667bb4e161953f80dff) feat(ci): implement dynamic tagging based on PEP 440 specifiers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:11:05+08:00*
- [394bfac](https://github.com/HafiziRuslan/RasPiAPRS/commit/394bfac84ddf37acc66967b33c030655f4011919) feat(ci): enhance version extraction in release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:48:57+08:00*
- [da24878](https://github.com/HafiziRuslan/RasPiAPRS/commit/da2487890c7400c15f12c2b51e6b910346c6508b) feat(release): make version and tag dynamic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:15:16+08:00*
- [155bb81](https://github.com/HafiziRuslan/RasPiAPRS/commit/155bb8119d0144cfe82666e7518e07de5754a796) feat(core): add apt package verification helpers and uv installation guard; remove duplicate legacy blocks and replace venv cleanup with uv venv --clear *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T03:12:48+08:00*
- [279746b](https://github.com/HafiziRuslan/RasPiAPRS/commit/279746b0eca6237a3d2512c37c8e71b10a9b019f) feat(main): add APRSHAMFINITY_ENABLE support and extend additional sender activation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T02:25:21+08:00*
- [285f2ba](https://github.com/HafiziRuslan/RasPiAPRS/commit/285f2bac93e5599da73d6c57bd8aefa7523a4e7b) feat(aprs): add APRSHamfinity support and update env.sample docs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T01:46:00+08:00*
- [6e1b38b](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e1b38b830512d91da0f6293e4ff86b085c795d0) feat(sequence): implement persistent per-message sequencing and telemetry sequencing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T22:45:41+08:00*
- [37032fd](https://github.com/HafiziRuslan/RasPiAPRS/commit/37032fdf524aec96112d0ab68f51335583c99f9b) feat(dmr): include Slot1/Slot2 indicators and color code in mmdvm_info string; adjust shift formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T07:30:24+08:00*
- [8703916](https://github.com/HafiziRuslan/RasPiAPRS/commit/870391656ec7971c7760481c899ee8847547fce0) feat(main): refine OS and kernel version string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T07:05:16+08:00*
- [aa456ba](https://github.com/HafiziRuslan/RasPiAPRS/commit/aa456ba32c1e0beb1432c49f0bbec7779a6f7c5e) feat(log): enhance log_msg with structured metadata and improved timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T00:59:23+08:00*
- [9d62383](https://github.com/HafiziRuslan/RasPiAPRS/commit/9d6238332840428e62686d9ffd1500d7e772682c) feat(logging): add ISO8601Formatter and update log format to include iso timestamp and extra fields *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T00:21:39+08:00*
- [92249c0](https://github.com/HafiziRuslan/RasPiAPRS/commit/92249c0595b45af5bdbfe04ef1829a3bc0fc3803) feat(vnstat): integrate vnstat traffic data into status output and update dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-05T23:54:10+08:00*
- [e9e3b76](https://github.com/HafiziRuslan/RasPiAPRS/commit/e9e3b76d1d1ed973950e1637639f95ba38d2d91f) feat(core): introduce library and log directories; migrate persistence to lib with pickle support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-05T04:25:02+08:00*
- [62ca252](https://github.com/HafiziRuslan/RasPiAPRS/commit/62ca252e111df4bfccb3edbfc45dca11fba627ad) feat(gpsd): throttle unhealthy GPSD warnings and reset on recovery *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T02:14:51+08:00*
- [920a661](https://github.com/HafiziRuslan/RasPiAPRS/commit/920a6613a5f9b53a5b66f520b7076612681e33c8) feat(logging): introduce NumberedRotatingFileHandler for numbered log rotation and switch to it; fix telegram message f-string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-03T20:22:53+08:00*
- [a071a2c](https://github.com/HafiziRuslan/RasPiAPRS/commit/a071a2ccb3da1c9f3fb45fc0b17eff71e17b7b3a) feat(main): add file-based logging and stdout preservation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-02T06:05:08+08:00*
- [99d225a](https://github.com/HafiziRuslan/RasPiAPRS/commit/99d225af6fdacd36e1f368038df7a0f6fbce51d3) feat(main): trigger environment recreation when pyproject.toml changes and clear python bytecode cache on sync *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T23:36:10+08:00*
- [dcb0f73](https://github.com/HafiziRuslan/RasPiAPRS/commit/dcb0f734c7f6700e0ed00993a8ac3470292c9567) feat(code): integrate memory history tracking in SystemStats *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T06:28:40+08:00*
- [17a7f63](https://github.com/HafiziRuslan/RasPiAPRS/commit/17a7f6371f768849d5257c53e41c96763669aa09) feat(main): improve telegram logger messaging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T04:31:27+08:00*
- [cd983b1](https://github.com/HafiziRuslan/RasPiAPRS/commit/cd983b1a81b219bcb917bb6cf6e658be7a75b88f) feat(release): update version to 0.1b8 across pipelines and artifacts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T02:11:45+08:00*

### 🐛 Bug Fixes in beta8

- [96d9f65](https://github.com/HafiziRuslan/RasPiAPRS/commit/96d9f650a4449bdfc6bad416214a5d299a0256c5) fix(gps): Improve GPS data handling and error resilience *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T21:13:09+08:00*
- [3c9ff34](https://github.com/HafiziRuslan/RasPiAPRS/commit/3c9ff34f1bed96b15ee4f4b157f169ebc06f6534) fix(main): remove redundant status sending after message delivery *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T05:29:57+08:00*
- [016c1b4](https://github.com/HafiziRuslan/RasPiAPRS/commit/016c1b4d7de6239241c3b3b74dd235ddfa814d40) fix(gps): remove redundant permission error handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:28:25+08:00*
- [914c46f](https://github.com/HafiziRuslan/RasPiAPRS/commit/914c46f24e93403d7bd1140774fe2591b3a49b0b) fix(main): improve GPSD error handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:13:47+08:00*
- [c76c738](https://github.com/HafiziRuslan/RasPiAPRS/commit/c76c73827b37f93063731a2d9c774500782eaf30) chore(main): add GPSD permission handling to setup script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:13:27+08:00*
- [568c314](https://github.com/HafiziRuslan/RasPiAPRS/commit/568c314d79f060fd22a2b65ee1c05029108856b8) fix(main): handle GPSD fetch errors properly *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T03:54:11+08:00*
- [04d3f7e](https://github.com/HafiziRuslan/RasPiAPRS/commit/04d3f7e5acfd1eb436e604da99db958b23395b47) fix(main): implement TPV and SKY stream processing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-21T23:54:48+08:00*
- [719ee61](https://github.com/HafiziRuslan/RasPiAPRS/commit/719ee61a8545af94d599dc963875951b131d8a05) docs(README): update formatting and add hardware section *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-20T01:20:09+08:00*
- [478be67](https://github.com/HafiziRuslan/RasPiAPRS/commit/478be67758caa6ba6a9835b3510fe7761b1b25cc) fix: attribute error on _current_pos *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-18T03:13:27+08:00*
- [1be44cc](https://github.com/HafiziRuslan/RasPiAPRS/commit/1be44cca7fda1807ed95eae49f56fe7f37301506) refactor(main): improve GPS data handling and fallback logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-17T21:23:01+08:00*
- [a9ddf70](https://github.com/HafiziRuslan/RasPiAPRS/commit/a9ddf709c6c96de8f72ed7d618704380772d58c9) fix(scheduler): increase random delay range for message sending *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-17T11:07:26+08:00*
- [a373c7b](https://github.com/HafiziRuslan/RasPiAPRS/commit/a373c7b0728b989a4b9979c7353d0ee745e58854) fix(main): improve GPS fallback handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-17T07:58:14+08:00*
- [c1681b0](https://github.com/HafiziRuslan/RasPiAPRS/commit/c1681b091b43afb3820b7875ea909fd171ef26d0) fix(message): limit appname in message to first two parts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T18:34:11+08:00*
- [bcd07a8](https://github.com/HafiziRuslan/RasPiAPRS/commit/bcd07a82a740b2f6b29bda401e3c0c10ab504988) fix(grid): update grid character case to lowercase *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-15T01:35:38+08:00*
- [e4e0041](https://github.com/HafiziRuslan/RasPiAPRS/commit/e4e00417abce73d60f341538123c1794a3c34fba) fix(utils): remove binary argument from naturalsize function call *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T07:19:40+08:00*
- [acdf634](https://github.com/HafiziRuslan/RasPiAPRS/commit/acdf6346d6fade131e68782b4c057196d2082078) fix(main): ensure iterator count never zero  - reset count to 1 when it becomes zero to avoid invalid state *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T04:57:53+08:00*
- [f7211ac](https://github.com/HafiziRuslan/RasPiAPRS/commit/f7211ac17d29399f254d526f2d60c059c228b5db) fix(main): correct log max bytes environment variable type *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T03:22:56+08:00*
- [da14e89](https://github.com/HafiziRuslan/RasPiAPRS/commit/da14e891c79d51a49bd78a59b229f43e0c91aa2e) fix(logging): correct log file size calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T03:21:14+08:00*
- [0b9cf00](https://github.com/HafiziRuslan/RasPiAPRS/commit/0b9cf00c12e4a967bbea22e6a7c14ba55bbd53ce) fix(telegram): update notification message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T22:08:58+08:00*
- [f8a203f](https://github.com/HafiziRuslan/RasPiAPRS/commit/f8a203f6ca88f3568bf1b4026cae00877dc8aff8) fix(telegram): fix committer URL to use username *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T22:00:29+08:00*
- [12faf11](https://github.com/HafiziRuslan/RasPiAPRS/commit/12faf11f7c882c16c577d56aba63815ae234554c) refactor(satellite): introduce SATFix and improve satellite data logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T22:39:53+08:00*
- [904a9af](https://github.com/HafiziRuslan/RasPiAPRS/commit/904a9af636720ca9795a51d47bedd12b8560235a) refactor(gps): use utc from last_valid_fix *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T18:56:55+08:00*
- [eaf2ee0](https://github.com/HafiziRuslan/RasPiAPRS/commit/eaf2ee074c3822191584701a0586bc29976275a5) fix(release): update version parsing to support pre-release suffixes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:47:50+08:00*
- [7f49aef](https://github.com/HafiziRuslan/RasPiAPRS/commit/7f49aefa9516cfd5d47052385dd6080e7cd869b6) fix(ci): tighten version parsing regex to disallow dots in pre-release strings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:44:45+08:00*
- [5214058](https://github.com/HafiziRuslan/RasPiAPRS/commit/5214058a99772842abdb50b85e24e9557265a93b) fix(release): update version parsing to support two-part version numbers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:43:34+08:00*
- [a44555a](https://github.com/HafiziRuslan/RasPiAPRS/commit/a44555a7096a2e669d5cd8b4849e6bb30823ad9c) fix(release): update version extraction in release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:52:11+08:00*
- [6aa3485](https://github.com/HafiziRuslan/RasPiAPRS/commit/6aa3485ca30d667cb9e671ab9221a0fcd32ec870) ci(release): update release tag generation logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:28:34+08:00*
- [b6c861b](https://github.com/HafiziRuslan/RasPiAPRS/commit/b6c861b74d2de440c886ae476f4afded2a5f087e) docs(env): fix APRS MySunday comment to APRSMYSunday to align with APRSMYSUNDAY_ENABLE in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T01:50:42+08:00*
- [e8c1d7a](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8c1d7a04942f319c3c0d24494d679ea54085432) fix(main): correct string join input in _fetch to avoid set literals *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T09:14:23+08:00*
- [9a147da](https://github.com/HafiziRuslan/RasPiAPRS/commit/9a147da3e3a847d2e85fbfcdd4a879f0c70ba5f2) refactor(main): format TX using humanize.metric and include offset, adjust output layout *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T08:20:46+08:00*
- [93e4c64](https://github.com/HafiziRuslan/RasPiAPRS/commit/93e4c642a1e57ccfb79ef6af2ee9966aa588bc79) fix(main): use tx directly in _fetch MHz string instead of str(tx) *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T07:31:11+08:00*
- [64fb651](https://github.com/HafiziRuslan/RasPiAPRS/commit/64fb651f0a968ee67aa3ebc421a0a0c149a967c6) fix(sbom): update sbom metadata and tool version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-07T13:53:45+08:00*
- [74bae3b](https://github.com/HafiziRuslan/RasPiAPRS/commit/74bae3be4514f7f2b72e058894d8150f7a2ef15a) style(network): fix net output formatting and standardize status text separators *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T04:48:29+08:00*
- [e49d7af](https://github.com/HafiziRuslan/RasPiAPRS/commit/e49d7afb342148789aaedbeb620182d2ae295e5f) fix(main): clamp APRS messages to fit limits and refine formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-05T23:15:52+08:00*
- [18aee1c](https://github.com/HafiziRuslan/RasPiAPRS/commit/18aee1c473bebadcd8bdb2fce780fd16f3aa9e25) fix(aprs): include qAR in path when from_call is set *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-05T19:17:01+08:00*
- [25b0ad3](https://github.com/HafiziRuslan/RasPiAPRS/commit/25b0ad3e2f3235ab405827f45fa87a27514d29bf) fix(aprs): adjust formatting of outgoing messages and position payload *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-05T18:08:54+08:00*
- [0d8542a](https://github.com/HafiziRuslan/RasPiAPRS/commit/0d8542a76c0b0d857ec8c6e2f4ded097ca27498b) fix(supply-chain): update SBOM with latest tool versions and timestamps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T22:29:18+08:00*
- [a3c8525](https://github.com/HafiziRuslan/RasPiAPRS/commit/a3c852525c6f1118752240783e7895a1f8a9478f) fix(deps): update python-dotenv to 1.2.2 and yarl to 1.23.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T10:06:27+08:00*
- [f5630f4](https://github.com/HafiziRuslan/RasPiAPRS/commit/f5630f4981c26030bca53fb7256b0142da40bf4c) fix(main.sh): remove unnecessary confirmation prompt from pyclean command *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T10:03:52+08:00*
- [39091ce](https://github.com/HafiziRuslan/RasPiAPRS/commit/39091ce419ec010fa3575e9c4bda64105ad582a1) fix(main): use APP_NAME prefix for lifecycle logs and shorten sleep in loop *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T02:32:52+08:00*
- [7c8ee36](https://github.com/HafiziRuslan/RasPiAPRS/commit/7c8ee367be97582e25ab99688d9f269b21817cfe) fix(gps): require non-empty satellites for SKY data; align tests *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-02T08:17:04+08:00*
- [8a11675](https://github.com/HafiziRuslan/RasPiAPRS/commit/8a1167581b307eff5818013bf1815909c2934a2b) docs(changelog): drop 'update' from changelog commit message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-28T17:58:15+08:00*
- [3fc3b6d](https://github.com/HafiziRuslan/RasPiAPRS/commit/3fc3b6d5d6a840e0c333072d48858fd09521a3cd) refactor(gps): remove Kalman filter smoothing for GPS data and simplify dead reckoning *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-28T17:51:43+08:00*
- [f266c54](https://github.com/HafiziRuslan/RasPiAPRS/commit/f266c541e14fa9eed6dc62027c3a135e69c7b95b) fix(main): use Message label in Telegram notification instead of Packet *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T23:21:24+08:00*
- [43a89de](https://github.com/HafiziRuslan/RasPiAPRS/commit/43a89de3e227a7b9a3ab0650d68e84b34752bf5f) fix(gps): include GPS availability in telemetry when satellites are detected *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T23:15:42+08:00*
- [701f94d](https://github.com/HafiziRuslan/RasPiAPRS/commit/701f94dfbabbf214812e3c46f747bdaf306fce62) fix(pyproject): standardize version string quotes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T21:06:15+08:00*
- [6e7711a](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e7711a67de67decfa67f8ab7f308fccff136493) refactor(address): remove "in" prefix from formatted address *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T20:08:54+08:00*
- [33a01c6](https://github.com/HafiziRuslan/RasPiAPRS/commit/33a01c669ba350d557502a68b69617c3ce9380b7) fix(toml): format cliff template for conditional timespan *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T06:31:56+08:00*
- [df59769](https://github.com/HafiziRuslan/RasPiAPRS/commit/df59769be9cac11fd9d6be704802f973a40a2372) fix(main): update speed threshold to 1 for position updates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T04:07:05+08:00*
- [22b167e](https://github.com/HafiziRuslan/RasPiAPRS/commit/22b167e11c9b62fcb62e13d521772cdf909a9276) fix(main): correct git sha retrieval for metadata *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T02:12:12+08:00*

### 💼 Other in beta8

- [3475509](https://github.com/HafiziRuslan/RasPiAPRS/commit/3475509ea1219978db50d53788fe292ecdc485a6) Correct GitHub username casing in FUNDING.yml *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T01:30:09+08:00*
- [89f212a](https://github.com/HafiziRuslan/RasPiAPRS/commit/89f212a7b54c1f4ed0f84e3d3782a63d713d2bc5) Add funding usernames for GitHub, Ko-fi, and Buy Me a Coffee *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T01:28:12+08:00*
- [2ea3f6c](https://github.com/HafiziRuslan/RasPiAPRS/commit/2ea3f6c95681cf29b496004e74960d79982c15a4) Add cron schedule for cache clearing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T01:09:41+08:00*
- [5e6e2c5](https://github.com/HafiziRuslan/RasPiAPRS/commit/5e6e2c54cf0d7e7af74e34be564a2745f62bee9a) Update issue templates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-01T01:48:12+08:00*
- [5980142](https://github.com/HafiziRuslan/RasPiAPRS/commit/59801429616fdd59c579553658c64248e7ac01ca) update(certifi): bump version to 2026.2.25 across multiple files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T21:27:49+08:00*

### 🚜 Refactor in beta8

- [c12d6cd](https://github.com/HafiziRuslan/RasPiAPRS/commit/c12d6cdcbca236bc85a0991916ecb4e18c5594c1) refactor(gpsd_retrieval): add retry logic to GPSD data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T23:47:54+08:00*
- [8918a3a](https://github.com/HafiziRuslan/RasPiAPRS/commit/8918a3a570ab3bc7df9efd1a28f1de1849c9b5b3) refactor(sys_stats): unify mmdvm info and phg *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T09:18:34+08:00*
- [7f40317](https://github.com/HafiziRuslan/RasPiAPRS/commit/7f40317c5d38489870e0c68a4a58a6174dc27d7d) refactor(send_position): optimize PHG handling for non-moving states *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T08:33:15+08:00*
- [95d7b7b](https://github.com/HafiziRuslan/RasPiAPRS/commit/95d7b7b3eb6da28f522f51fdae7392571370cc7d) refactor(position): simplify position message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T08:14:58+08:00*
- [95fa0bf](https://github.com/HafiziRuslan/RasPiAPRS/commit/95fa0bfad51c635a1a3a546fd1c7a8189840f747) refactor(gps): improve fallback logic and parameter handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T05:24:33+08:00*
- [f9ea15c](https://github.com/HafiziRuslan/RasPiAPRS/commit/f9ea15c666f071ff31e75ca74b7ac47026b30f89) refactor(gps): remove gps data processing for POLL *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T03:11:18+08:00*
- [5471ab2](https://github.com/HafiziRuslan/RasPiAPRS/commit/5471ab252359fec09608dd6586b60a58d452a023) refactor(connect): remove commented filter line *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T02:51:18+08:00*
- [c79fe98](https://github.com/HafiziRuslan/RasPiAPRS/commit/c79fe98459100c63bff1b7f482a90b74b7effa7c) refactor(main): optimize GPSD client configuration and remove unnecessary code *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-22T00:58:24+08:00*
- [12b8014](https://github.com/HafiziRuslan/RasPiAPRS/commit/12b8014dea7925498aa40fe0ecabb745914500ae) refactor(speed): adjust speed thresholds for symbol selection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-21T03:10:06+08:00*
- [6fd9d22](https://github.com/HafiziRuslan/RasPiAPRS/commit/6fd9d2203c01965d8d02c763c1a6c9328d17d33b) refactor(smartbeaconing): optimize smart beaconing configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-20T22:30:39+08:00*
- [c5a688d](https://github.com/HafiziRuslan/RasPiAPRS/commit/c5a688db85570f87b0aa4714f9a230de6ce2b3f3) refactor(telegram): optimizetelegram message template *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-20T21:10:54+08:00*
- [f5391f4](https://github.com/HafiziRuslan/RasPiAPRS/commit/f5391f410568e2397b5b38b8cc7006684a40b9e8) refactor(main): improve os info formatting for readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-18T23:47:40+08:00*
- [d6fd353](https://github.com/HafiziRuslan/RasPiAPRS/commit/d6fd353714b37e70173d97d357b77099cac3b343) refactor(position): reorder speed and course display *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T18:54:40+08:00*
- [d42ec24](https://github.com/HafiziRuslan/RasPiAPRS/commit/d42ec24163f98cc99590bd1393fd30b4a545d4ed) refactor(polling): Add GPS unreliability check to skip polling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-15T12:35:32+08:00*
- [f9a464e](https://github.com/HafiziRuslan/RasPiAPRS/commit/f9a464e47f6477bf5c13fd4c4a16f5f8d704fa38) refactor: simplify message tracking logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-15T03:19:36+08:00*
- [e43ce21](https://github.com/HafiziRuslan/RasPiAPRS/commit/e43ce21dc1180ba7aec5853fc724e238f766be84) refactor(config): introduce Config dataclass for centralized configuration management *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-15T02:53:28+08:00*
- [75f3dcd](https://github.com/HafiziRuslan/RasPiAPRS/commit/75f3dcd9b42154e8c971d19c71a9c67bdbcfc759) refactor: improve code readability in main.py by reformatting long strings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T07:11:59+08:00*
- [f2a0084](https://github.com/HafiziRuslan/RasPiAPRS/commit/f2a008455f100e6c78f77127fee40a8bfab56cbf) refactor(server): optimize tg_pos formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T06:59:04+08:00*
- [10072a2](https://github.com/HafiziRuslan/RasPiAPRS/commit/10072a22841c95250242e14b8563aeb2f7a58caf) refactor(main): split GPSD debug logs into position and satellite *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T06:49:05+08:00*
- [d9ebfee](https://github.com/HafiziRuslan/RasPiAPRS/commit/d9ebfee709791603d098bcfe6fa01dc71cfafc77) refactor(main): move logging from get_loc_and_sat to run_polling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T06:24:51+08:00*
- [8d319d8](https://github.com/HafiziRuslan/RasPiAPRS/commit/8d319d855375463f8c7984e35a4ac402d855d0a0) refactor(system_stats): use cfg.sleep for history window *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T04:51:32+08:00*
- [050032f](https://github.com/HafiziRuslan/RasPiAPRS/commit/050032fa41c966fb8010dbdec67555e1ff60ecff) refactor(system-stats): rename memory metrics to VRAM *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T04:34:54+08:00*
- [9506133](https://github.com/HafiziRuslan/RasPiAPRS/commit/9506133b9b5f0f8d69d79e838e7ad2c2281acddc) refactor(stats): standardize CPU load tracking *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T04:26:14+08:00*
- [5441167](https://github.com/HafiziRuslan/RasPiAPRS/commit/5441167403cd913b9221bb11f3e63145427a7975) refactor(telegram workflow): simplify commit message format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T03:45:12+08:00*
- [c28edad](https://github.com/HafiziRuslan/RasPiAPRS/commit/c28edadc128070be354f54666055f2aca9a56683) refactor: standardize project naming convention *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T23:41:06+08:00*
- [a4afd9f](https://github.com/HafiziRuslan/RasPiAPRS/commit/a4afd9f99ff705ed90537163577ab272f0ea671e) refactor(GPS): enhance logging format for position and satellite data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T22:53:56+08:00*
- [c852b1c](https://github.com/HafiziRuslan/RasPiAPRS/commit/c852b1c026410a60fa5d7ea0ca65e84ae497bb32) refactor(logging): enhance debug message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T19:00:47+08:00*
- [0ec677d](https://github.com/HafiziRuslan/RasPiAPRS/commit/0ec677d9facc7f5ef246b22b78995d4b0e05b97a) refactor(timestamps): formatting and GPS sync *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T18:06:13+08:00*
- [e862455](https://github.com/HafiziRuslan/RasPiAPRS/commit/e86245579caeb4761f043de6aa08a5e2012781ff) refactor(main): filter None values in string joins *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T17:50:51+08:00*
- [e898df2](https://github.com/HafiziRuslan/RasPiAPRS/commit/e898df2e5e46825352f3e1a7f8833fa7007cd94c) refactor(aprs): centralize timestamp generation and unify time source *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T17:46:58+08:00*
- [e41fb92](https://github.com/HafiziRuslan/RasPiAPRS/commit/e41fb92a90d7441d4b4969cdf37a532320e5997d) refactor(message): improve scheduled message sending concurrency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T05:01:46+08:00*
- [c981c81](https://github.com/HafiziRuslan/RasPiAPRS/commit/c981c8123850befebb5492d53cd39d963ef6fda5) refactor(core): improve app metadata generation and update default version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:34:11+08:00*
- [a17b7ea](https://github.com/HafiziRuslan/RasPiAPRS/commit/a17b7ea1f88660819d040aa0ff2b9f997cfa1eeb) refactor(release): simplify version parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:18:25+08:00*
- [e08f40c](https://github.com/HafiziRuslan/RasPiAPRS/commit/e08f40ce1f210ff7a7f80a6141ee988b9fa0592d) refactor(release): extract project name from pyproject.toml for release filename and logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:04:34+08:00*
- [dcb831d](https://github.com/HafiziRuslan/RasPiAPRS/commit/dcb831d69c2b5b3ed44e04a221dfbb3c0faaa56a) refactor(ci): split release workflow into version and build jobs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:37:10+08:00*
- [5e70c65](https://github.com/HafiziRuslan/RasPiAPRS/commit/5e70c655a8c68db858d5ae1503b4f3289c5f592a) refactor(sys_stats): improve MMDVMHost info formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T02:52:25+08:00*
- [bf77e72](https://github.com/HafiziRuslan/RasPiAPRS/commit/bf77e7271e825c2c06adc031492420f2085adcba) refactor(main.sh): simplify script structure and improve organization *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T07:08:48+08:00*
- [ae77b99](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae77b998812a3b240c7345c5384fcd421d3c936d) refactor(main.sh): remove .env file existence check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T06:53:39+08:00*
- [7825676](https://github.com/HafiziRuslan/RasPiAPRS/commit/782567601bc6228b8a0613436978bbaba9e27a1e) refactor(main): overhaul startup script for robustness, logging, and dependency management *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T03:40:52+08:00*
- [bbc7a56](https://github.com/HafiziRuslan/RasPiAPRS/commit/bbc7a568bddb9e4388d0a27a7305985017c2d89e) refactor(main): overhaul smart beaconing to remove parked coords and switch to time-based rate/turn logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-11T02:09:52+08:00*
- [78326a5](https://github.com/HafiziRuslan/RasPiAPRS/commit/78326a55b143a9859ed745cb5c95ab4d575376e4) refactor(telegram): format status text with bold timestamp and labeled Time/Text sections *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T02:44:32+08:00*
- [20b47c5](https://github.com/HafiziRuslan/RasPiAPRS/commit/20b47c58a9ce3956be33384716a69ee0345806e2) refactor(main): update persistent counter storage paths for Sequence and Timer *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T01:27:11+08:00*
- [9e43323](https://github.com/HafiziRuslan/RasPiAPRS/commit/9e43323ab9862b15293937e0bebb4fca51c5d5b7) refactor(main): refine APRS path formatting and Telegram message construction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-08T02:41:46+08:00*
- [b1a5d08](https://github.com/HafiziRuslan/RasPiAPRS/commit/b1a5d08339f67cc038e0517e0aa6c1b63fd99e07) refactor(main): remove Telegram notification support by deleting send_notification function and its call sites *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-08T02:13:06+08:00*
- [33199bd](https://github.com/HafiziRuslan/RasPiAPRS/commit/33199bd68471fab05c669256bf56cc768560f3cf) refactor(aprs): rename header parameters and GPS field; update telemetry label *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T22:50:50+08:00*
- [e8243b9](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8243b9c1cd0a60984e51e5728c23945cc2cd585) refactor(format_address): adjust spacing and separators to remove comma before flag and unify with space join *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T04:33:06+08:00*
- [dc14831](https://github.com/HafiziRuslan/RasPiAPRS/commit/dc14831e0fcdeac5be765caa5d4483d2a456b47a) refactor(main): simplify address formatting and telemetry strings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-06T03:53:55+08:00*
- [8f725a3](https://github.com/HafiziRuslan/RasPiAPRS/commit/8f725a3f88c1ea09f16d975fa423af594df345d9) refactor(deps): remove manual pycache cleanup; use uv tool pyclean and uv sync when internet is available *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T09:47:14+08:00*
- [2eab036](https://github.com/HafiziRuslan/RasPiAPRS/commit/2eab03626115851bd3147502433ffcd282112ea6) refactor(uptime): switch to precisedelta for precise uptime output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-27T21:52:53+08:00*
- [bcd4bac](https://github.com/HafiziRuslan/RasPiAPRS/commit/bcd4bac6c07b52d2d7993c1b1a54d066f4865f20) refactor(main): consolidate message line formatting for Telegram log *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-26T16:11:11+08:00*
- [87f570b](https://github.com/HafiziRuslan/RasPiAPRS/commit/87f570b56223a51139336158392eeee74c6c9cc4) refactor(main): adopt iterator protocol for Sequence and replace load/save with next() usage; update timer handling and header cadence *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-26T16:06:30+08:00*
- [2f9a03f](https://github.com/HafiziRuslan/RasPiAPRS/commit/2f9a03fff50c4da00f7bc9fcb72007b0da08133e) refactor(main): include addrcall in tracking key and use per-source per-addrcall sequence *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-26T16:02:50+08:00*
- [eef34d7](https://github.com/HafiziRuslan/RasPiAPRS/commit/eef34d7a36fec0518f000bb4d719d4ca285db6ec) refactor(status): simplify gps status reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T20:12:28+08:00*
- [a90e895](https://github.com/HafiziRuslan/RasPiAPRS/commit/a90e8954788f7e111abbd9a502030c6173a0e4ed) refactor(main): simplify history handling and caching *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T06:38:50+08:00*

### 📚 Documentation in beta8

- [7b01d04](https://github.com/HafiziRuslan/RasPiAPRS/commit/7b01d043b34b59c6c4e982582fa5c5db66b43adc) docs(README): add GPS-related dependencies and installation steps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:13:06+08:00*
- [49a6890](https://github.com/HafiziRuslan/RasPiAPRS/commit/49a689035d0a2efa41a4004c57e5dc798b9aa498) docs(symbols): update symbols database with comprehensive descriptions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-21T05:24:10+08:00*
- [a0722ad](https://github.com/HafiziRuslan/RasPiAPRS/commit/a0722ad50340011f0f883a31bb9419411f2b23e7) style(docs): update sponsorship badges and payment options *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-18T21:56:47+08:00*
- [3c012f0](https://github.com/HafiziRuslan/RasPiAPRS/commit/3c012f0ae038144298282fa8d68eba9b0a23786e) docs(telegram): improve commit message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T22:03:48+08:00*
- [8bd168f](https://github.com/HafiziRuslan/RasPiAPRS/commit/8bd168f6cebd90b022ba5e6ad38d8c603527886e) docs: update README with mirrors and donation link *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T01:48:29+08:00*
- [5fb2327](https://github.com/HafiziRuslan/RasPiAPRS/commit/5fb2327ebd9a47fe5d37faa2e513641ff09b2bdc) docs: update mirror repositories terminology *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T22:28:18+08:00*
- [799b2ce](https://github.com/HafiziRuslan/RasPiAPRS/commit/799b2cef3c49f51558f8d9b35a896a3b801ce1fb) docs: add Code of Conduct guidelines *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-01T02:12:07+08:00*
- [d559450](https://github.com/HafiziRuslan/RasPiAPRS/commit/d559450f35015c7b23378f5e41b5ebca74229e32) docs: add contributing guidelines to project *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-01T02:12:01+08:00*
- [fe32d40](https://github.com/HafiziRuslan/RasPiAPRS/commit/fe32d40d4a06985148952bde45505f7cdecf0eae) docs: add pull request template with guidelines and checklist *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-01T02:07:25+08:00*

### ⚡ Performance in beta8

- [9808bd4](https://github.com/HafiziRuslan/RasPiAPRS/commit/9808bd4fa2118e2abc1d278e8ac1673fc45f51e7) perf(config): cache .env mtime to skip unnecessary reloads *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T10:59:43+08:00*
- [db87055](https://github.com/HafiziRuslan/RasPiAPRS/commit/db87055d8bca103dead859181c285d39900d2cac) perf(cache): extend ttl for os_info and mmdvm_info from 300 to 3600 seconds *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-09T07:34:23+08:00*
- [dabe631](https://github.com/HafiziRuslan/RasPiAPRS/commit/dabe6315ae46108881020e60c6a87fe652ca0113) perf(process_loop): extend sleep to 1s after sending status to reduce CPU usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-04T02:04:20+08:00*

### 🎨 Styling in beta8

- [f41da33](https://github.com/HafiziRuslan/RasPiAPRS/commit/f41da33f116d820475929258f8bc38d4103eb210) style: rename directories to match project name *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T23:24:37+08:00*

### 🧪 Testing in beta8

- [0401f42](https://github.com/HafiziRuslan/RasPiAPRS/commit/0401f420fb12a6d39614e1e986cd5eb7bbcf2a31) test(gps): make gpsd socket configurable *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:45:09+08:00*

### ⚙️ Miscellaneous Tasks in beta8

- [a6db83b](https://github.com/HafiziRuslan/RasPiAPRS/commit/a6db83b4549c044d7ed92a86a8d2617d5dbebfed) chore(main): reorganize application initialization sequence *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-23T04:49:11+08:00*
- [d7d9d22](https://github.com/HafiziRuslan/RasPiAPRS/commit/d7d9d22e837d7f26192dccb212626b1e642bf363) ci(workflow): rename telegram job, improve message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-20T22:44:16+08:00*
- [29ded3e](https://github.com/HafiziRuslan/RasPiAPRS/commit/29ded3ef2eac9681e5f4cde32ca79b8b724384ba) chore(deps): update python-telegram-bot to v22.7 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-17T10:42:52+08:00*
- [511826c](https://github.com/HafiziRuslan/RasPiAPRS/commit/511826cccfad51dd0dbae16a29787c728597c274) chore(misc): update metrics visualization image *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-17T03:06:57+08:00*
- [c89eff0](https://github.com/HafiziRuslan/RasPiAPRS/commit/c89eff05396850adeacf5b00ebc4b5b10b1e52f4) ci(telegram): revert workflow to workflow_run trigger *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-16T19:02:50+08:00*
- [0d2a1c9](https://github.com/HafiziRuslan/RasPiAPRS/commit/0d2a1c98ee4114b3189546f09182a0dfa0c791e2) chore(sbom): update sbom for uv 0.10.10 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T12:20:34+08:00*
- [ae15ad7](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae15ad73842f82e039d0c7386c2bf7db20b9b58f) chore(ci): remove sbom from release exclusions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T12:20:23+08:00*
- [07e290f](https://github.com/HafiziRuslan/RasPiAPRS/commit/07e290f33aa1f6db1ca8349da3df3dfa77df26f8) chore(config): add support for APRSPHNet, APRSaturday, and APRSHamfinity events *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T09:38:55+08:00*
- [ee64b48](https://github.com/HafiziRuslan/RasPiAPRS/commit/ee64b4822bb44531448227b63775a4ce6708bb5b) chore(gps): revert commit 57ebde3 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T06:15:15+08:00*
- [dcccbec](https://github.com/HafiziRuslan/RasPiAPRS/commit/dcccbecc4db3842b57a3d13d2a466fb7948b2395) chore(main): reduce log rotation defaults *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-14T03:24:13+08:00*
- [703eccb](https://github.com/HafiziRuslan/RasPiAPRS/commit/703eccbb634e2a81a905087d326b4c5d3db3d1a2) build(env): Optimize environment recreation with uv venv -c *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T23:52:23+08:00*
- [34cf38b](https://github.com/HafiziRuslan/RasPiAPRS/commit/34cf38bfc22d77777f5752a75ca7b035894672f2) ci(github): add telegram notification workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-13T21:57:31+08:00*
- [9ddc6c7](https://github.com/HafiziRuslan/RasPiAPRS/commit/9ddc6c731bceb4efa0bbb96878d7536a7c433d4f) chore(config): update funding URLs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T10:25:44+08:00*
- [b34e9d5](https://github.com/HafiziRuslan/RasPiAPRS/commit/b34e9d519df9b28399c3dc3a384fd4ea919b4779) chore(ci): add read permission to release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T04:23:58+08:00*
- [b9cb294](https://github.com/HafiziRuslan/RasPiAPRS/commit/b9cb294d368c09ce6531248ea930dc9bf939fa71) chore: enable paths-ignore for .github directory in release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:55:57+08:00*
- [9fa3d9e](https://github.com/HafiziRuslan/RasPiAPRS/commit/9fa3d9ea1fe57c16ab73601c947916ae98381654) chore(ci): remove paths-ignore for .github/ changes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:37:32+08:00*
- [3a176d4](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a176d49314c51630c7492cc3f35e746912c2455) chore(release): bump project version to 0.1b8 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:29:21+08:00*
- [a81f195](https://github.com/HafiziRuslan/RasPiAPRS/commit/a81f195055dd16f7a8137a7eb1ee25c12bc728fa) build(ci): improve version extraction from pyproject.toml *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:25:04+08:00*
- [6c9c23b](https://github.com/HafiziRuslan/RasPiAPRS/commit/6c9c23bce490a970bad128af3c131234537f2368) chore(gitignore): unignore .github directory *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:24:38+08:00*
- [963f446](https://github.com/HafiziRuslan/RasPiAPRS/commit/963f4460e49fd431a3f91c12a249b592c2531a4e) chore(release): bump version to 0.1.1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:20:50+08:00*
- [3e72935](https://github.com/HafiziRuslan/RasPiAPRS/commit/3e72935402eba781977f63c82edaa1e34e2d97e4) ci(release-workflow): ignore .github path for push events *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T03:02:04+08:00*
- [01b3452](https://github.com/HafiziRuslan/RasPiAPRS/commit/01b3452a5bb632a6921d67c95690780113bde242) chore(gitignore): add rule to ignore hidden files at root *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-12T02:55:26+08:00*
- [9537de9](https://github.com/HafiziRuslan/RasPiAPRS/commit/9537de981e16ad9a44a31bea14a2cb15b6d2c271) chore: update GitHub repository URLs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-03-07T21:43:22+08:00*
- [0dd21a0](https://github.com/HafiziRuslan/RasPiAPRS/commit/0dd21a03fcb5d1de0e16c92d7a486937e561b24b) chore(sbom): refresh SBOM metadata and bump uv to 0.10.7 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-28T01:36:30+08:00*
- [a794021](https://github.com/HafiziRuslan/RasPiAPRS/commit/a7940211f9e63cb57092a0ea68ab4e39755ddc66) ci(changelog): include short SHA in changelog update commit message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-26T00:02:34+08:00*

---

## [beta7] - (2026-02-25T01:48:56+08:00)

- 82 commit(s) contributed to the release.
- 8 day(s) passed between releases.

### 🚀 Features in beta7

- [ed79d71](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed79d71bea3d95fe2f3f119f95e10748ff8e2719) feat(gps): introduce GPSDPoller with retryable GPSD data access *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T01:48:56+08:00*
- [6021219](https://github.com/HafiziRuslan/RasPiAPRS/commit/60212193e7256887492d09436087f137bf312f78) feat(main): fix metadata format string for app versioning *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T01:21:54+08:00*
- [91d7186](https://github.com/HafiziRuslan/RasPiAPRS/commit/91d718616c0d606916ba877a1487cb9d7fa85846) feat(main): reset Kalman filter on GPS jump detection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T00:26:25+08:00*
- [4f09876](https://github.com/HafiziRuslan/RasPiAPRS/commit/4f09876482a3a797b1c0eea2114b4fc5ec7bd8b8) feat(gps): introduce Kalman smoothing and dead-reckoning for GPS *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T00:22:03+08:00*
- [391ff78](https://github.com/HafiziRuslan/RasPiAPRS/commit/391ff78d32a127c2e9a724d97aae8fdd7a5d91fa) feat(gps): integrate GPSHandler for gpsd access and fallback logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-24T23:37:11+08:00*
- [511520b](https://github.com/HafiziRuslan/RasPiAPRS/commit/511520bf5432423588db22c3574b70cea4627fb7) feat(main): add APRS and GPS utilities for enhanced geolocation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-24T23:26:09+08:00*
- [c7dadcb](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7dadcbf2a0fd446ac54887ec1e69bce1693f4ae) feat(main): log cached position and remove cache warning *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-24T00:42:36+08:00*
- [f6b32fe](https://github.com/HafiziRuslan/RasPiAPRS/commit/f6b32fe6bbb8fe53679697f41f887f0b00eb0fc8) feat(main): initialize global cache and ensure cache dir exists *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T05:19:52+08:00*
- [9bd7cf6](https://github.com/HafiziRuslan/RasPiAPRS/commit/9bd7cf625409dc580ef87e1df32d01bfe650341f) feat(main): add robust caching with defaults and temp fetch helper *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T04:09:30+08:00*
- [18e2c18](https://github.com/HafiziRuslan/RasPiAPRS/commit/18e2c1830a59a7ffb4f64b3aa2792d71f4187d50) feat(main): integrate APRSSender and refactor helpers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T03:32:59+08:00*
- [96d719d](https://github.com/HafiziRuslan/RasPiAPRS/commit/96d719db63739fd4b5677f3141c1c5333ca48cbe) feat(main): introduce persistent dict-based cache and tracking *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T23:58:35+08:00*
- [cc61f21](https://github.com/HafiziRuslan/RasPiAPRS/commit/cc61f210fd7377ab962979fb5e802b7a5ef6eaa6) feat(src/main): add relay path to payload and telegram log *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T22:53:28+08:00*
- [f92766b](https://github.com/HafiziRuslan/RasPiAPRS/commit/f92766b47479f858c62b7b97b7c87830a0db7c73) feat(config): support additional sender config and message routing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T21:34:36+08:00*
- [b0ba844](https://github.com/HafiziRuslan/RasPiAPRS/commit/b0ba844f58a94e3c9cc1f7e5047211d10a18bd60) feat(performance): introduce persistent file-based counters for seq and timer *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T19:28:01+08:00*
- [4fab0f9](https://github.com/HafiziRuslan/RasPiAPRS/commit/4fab0f903b046fc2ecf2f30fc29e6df8c290790e) feat(system): update python deps to require Python >= 3.13 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T01:19:37+08:00*
- [b557f26](https://github.com/HafiziRuslan/RasPiAPRS/commit/b557f26475534cd8c876a3a1ce2db3a4966a47ba) feat(config): add aprsthursday and aprsmysunday schedules *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T00:48:30+08:00*
- [aacad2c](https://github.com/HafiziRuslan/RasPiAPRS/commit/aacad2c5357e09c0d0d8b62d22b78462bc79d74a) feat(main): integrate gpsd and telegram options through config-driven envs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-21T23:15:42+08:00*
- [20185ae](https://github.com/HafiziRuslan/RasPiAPRS/commit/20185ae596044f3b7f744397bea4d4ff9fa78bd7) feat(pylock): broaden python version support and add macOS wheels *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-21T00:02:58+08:00*
- [b7bcac9](https://github.com/HafiziRuslan/RasPiAPRS/commit/b7bcac9f8a80f1e705695abe277796eeb2ecc724) feat(main): improve startup, robustness and resilience *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T23:27:23+08:00*
- [e6e7658](https://github.com/HafiziRuslan/RasPiAPRS/commit/e6e7658b9c67d41a2d56ebac319a6d73df0c4557) feat(main): simplify and centralize app metadata loading *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T22:57:17+08:00*
- [5e409a2](https://github.com/HafiziRuslan/RasPiAPRS/commit/5e409a2f5759b38a49187b7b7d2da1b7e7a0a4e3) feat(main): handle missing git gracefully in metadata retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T22:48:46+08:00*
- [6054d49](https://github.com/HafiziRuslan/RasPiAPRS/commit/6054d49cb382c9ee04b864f52ca469520b8c92f1) feat(main): integrate dynamic app metadata and update references *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T22:32:31+08:00*
- [ef0fee4](https://github.com/HafiziRuslan/RasPiAPRS/commit/ef0fee43ca828483e7c5fcbb54c3ba33ad3bdd83) feat(pyproject): update project metadata and URLs in pyproject.toml *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T22:32:24+08:00*
- [6d8d0d1](https://github.com/HafiziRuslan/RasPiAPRS/commit/6d8d0d10e5379478acf0ac5d062d9da45381a1d5) feat(config reload): add dynamic config reload and signal handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T06:09:08+08:00*
- [6c2d10a](https://github.com/HafiziRuslan/RasPiAPRS/commit/6c2d10a133da24aa9bf86147c92dc200b2090567) feat(main): add startup and shutdown log messages in tg_logger *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T06:03:34+08:00*
- [1de9f46](https://github.com/HafiziRuslan/RasPiAPRS/commit/1de9f460f9975f6eee740406399bf75889090dbb) feat(main): integrate initial GPS position beaconing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:58:22+08:00*
- [7685608](https://github.com/HafiziRuslan/RasPiAPRS/commit/7685608badb4b25f4f096582d3df9f19bdcf39f6) feat(system stats): integrate SystemStats class and refactor usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:52:24+08:00*
- [f9d8587](https://github.com/HafiziRuslan/RasPiAPRS/commit/f9d85873cc046aaf26e09ac3935f4f8ce7d96f71) feat(main): add centralized location retrieval helper *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:25:51+08:00*
- [f8c6050](https://github.com/HafiziRuslan/RasPiAPRS/commit/f8c60501d226a7be8e776bc45dc57eb30361e211) feat(telegram): refactor telegram logger to externalize location state *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:11:32+08:00*
- [d08bf82](https://github.com/HafiziRuslan/RasPiAPRS/commit/d08bf82496a8587fb1fb089aaa52ad6d2eaf7b4b) feat(main): skip sending when speed below threshold *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:06:25+08:00*
- [12a3e44](https://github.com/HafiziRuslan/RasPiAPRS/commit/12a3e4442fdfea97f5d128542ce6e7bc5ba34c96) feat(main): tighten type hints and defaults for logging and GPS *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T04:19:27+08:00*
- [910a205](https://github.com/HafiziRuslan/RasPiAPRS/commit/910a205a3e5cc635950a2137adae98999c3835f4) feat(readme): adjust sudo permissions note and cron path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T01:30:45+08:00*
- [ce1c2f6](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce1c2f6e3460cd60bcb44cf4acbec1322ae6bbc0) feat(core): integrate extensive dependency updates and v2.6.1 lockfile overhaul *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T03:08:24+08:00*
- [7d84c9e](https://github.com/HafiziRuslan/RasPiAPRS/commit/7d84c9e470a4002859e3a0ef30aa9b35227f04a9) feat(src.main): add gpsd data retrieval with retries and async helper *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T03:02:00+08:00*
- [f0d04e1](https://github.com/HafiziRuslan/RasPiAPRS/commit/f0d04e10d85b4b177e4c748a1b9360bdf97fad37) feat(main): add GPSD data fetching and caching utilities *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:23:12+08:00*
- [aa420b5](https://github.com/HafiziRuslan/RasPiAPRS/commit/aa420b56850ead866f5e8975da8de7e3085d441d) feat(main): minor code cleanup and formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:02:28+08:00*
- [09ed6fc](https://github.com/HafiziRuslan/RasPiAPRS/commit/09ed6fcf41774509409ba4a1d59daca3869f8f84) feat(main): simplify GPS handling and add GPS cache support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T01:12:39+08:00*
- [eb820aa](https://github.com/HafiziRuslan/RasPiAPRS/commit/eb820aa68140db645ca03c7d1142c99aac0292a6) feat(chore): bump version to 0.1.7 across config and dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T00:48:01+08:00*

### 🐛 Bug Fixes in beta7

- [3107ba3](https://github.com/HafiziRuslan/RasPiAPRS/commit/3107ba3c16c935894a8e362bd8d281fce6ba48ef) fix(config): remove trailing newline in pyproject and update sbom metadata *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T01:33:17+08:00*
- [e06f156](https://github.com/HafiziRuslan/RasPiAPRS/commit/e06f156dcf75611b25c2b3c8308224d8e50d57b0) fix(main): correct speed unit conversion *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-25T01:10:58+08:00*
- [8b49da9](https://github.com/HafiziRuslan/RasPiAPRS/commit/8b49da97cea03aadba63b97bc4503e5cf7dfaccb) fix(main): adjust gpsd health check delays and spacing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-24T23:10:35+08:00*
- [9b08166](https://github.com/HafiziRuslan/RasPiAPRS/commit/9b0816621554a62ac162f3e45130b0f3286dab7f) fix(main): adjust gpsd handling and health check logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-24T23:02:24+08:00*
- [417aaed](https://github.com/HafiziRuslan/RasPiAPRS/commit/417aaedeeaff34a930fcf21c2f3dcd2cb35b388f) fix(main): adjust tracking to use isoformat timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-24T08:05:39+08:00*
- [096b392](https://github.com/HafiziRuslan/RasPiAPRS/commit/096b3925ad17c5f8a8fcf561ace9fd2eef38f169) fix(main): correct typo in geolocation comment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T05:20:58+08:00*
- [bf0af25](https://github.com/HafiziRuslan/RasPiAPRS/commit/bf0af25e77dbc59bc9445c580428fc4608e17eb5) fix(code): align strings and payload formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T04:54:46+08:00*
- [18d1050](https://github.com/HafiziRuslan/RasPiAPRS/commit/18d105074aea3e94c39147ad80bf8727f3f4baec) fix(readme): update metrics wording and optional GPS label *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T04:54:15+08:00*
- [6ad760c](https://github.com/HafiziRuslan/RasPiAPRS/commit/6ad760c6bffa33fff64fb1d81881c61cc3ac1269) fix(cleanup): track cpu temperature and correct load gauge *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T03:13:50+08:00*
- [5729df7](https://github.com/HafiziRuslan/RasPiAPRS/commit/5729df7100a9940fd89d2fe81306d5aebb263736) fix(main): refactor APRS messaging to support tz and robust packet sending *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T00:49:13+08:00*
- [ee437c6](https://github.com/HafiziRuslan/RasPiAPRS/commit/ee437c692abeff4a90a8017872b17115250c5964) fix(sqlite): migrate to persistent dict and adjust sequence handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T00:24:35+08:00*
- [6e14b8b](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e14b8b676ccb24e59ee7c8cc3f4e782196a2a5b) fix(cliff): standardize quote usage in cliff.toml *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T23:34:51+08:00*
- [f461d81](https://github.com/HafiziRuslan/RasPiAPRS/commit/f461d81856ef41e68c4bfa2dd242072d07d7999a) fix(main): format path as comma-separated list in tg message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T23:22:43+08:00*
- [56a6429](https://github.com/HafiziRuslan/RasPiAPRS/commit/56a64293c566b5fa109933ba12f94c125253c274) fix(core): simplify path_str when from_call is true *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T23:18:04+08:00*
- [d906f24](https://github.com/HafiziRuslan/RasPiAPRS/commit/d906f24b9cefee52af719bcfb7f4ff4ff5a2bc2e) fix(configure): adjust env sections and script message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T23:04:39+08:00*
- [1d1273e](https://github.com/HafiziRuslan/RasPiAPRS/commit/1d1273ec67b2f84d845cb3cd3284e76e2184c12d) fix(main): track per-source delivery to prevent duplicates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T22:11:58+08:00*
- [f1fd954](https://github.com/HafiziRuslan/RasPiAPRS/commit/f1fd95410fea59a7867d367d3221653a0da1a308) fix(config): document optional default filters and update env hints *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T22:00:58+08:00*
- [86f3203](https://github.com/HafiziRuslan/RasPiAPRS/commit/86f32038d639d3d6af3aa9360b37ebcd8c8d2013) fix(env)(dotenv): correct ADDITIONAL_SENDER format in .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T21:55:48+08:00*
- [85fd4d6](https://github.com/HafiziRuslan/RasPiAPRS/commit/85fd4d62b6f6e73b2bac99b5d964e3b4007a4d22) fix(config and logging): add telegram_msg_topic_id support and use topic_id in logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T21:44:35+08:00*
- [3da3b49](https://github.com/HafiziRuslan/RasPiAPRS/commit/3da3b491fe4328d02f9ebc8612838862a3431d8a) fix(main): update config paths and payload format for aprs app *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T20:11:43+08:00*
- [c47ec4b](https://github.com/HafiziRuslan/RasPiAPRS/commit/c47ec4b7b60973a5d599b7112a5a13b08ea7fed3) fix(refactor): correct uptime formatting in _fetch *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T20:01:00+08:00*
- [bca9ece](https://github.com/HafiziRuslan/RasPiAPRS/commit/bca9ece8a866a20ea5f68f9b6ee41fab352c7895) fix(main): reduce sleep interval for loop cadence *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T19:29:38+08:00*
- [a58d04a](https://github.com/HafiziRuslan/RasPiAPRS/commit/a58d04a69fd997f5f2c4fddbf9d6c78dc4ce0e68) fix(api): correct APRSMySunday message tag spelling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T19:01:36+08:00*
- [9cfc0bd](https://github.com/HafiziRuslan/RasPiAPRS/commit/9cfc0bd07297febb0533ebce7f843f53d4df1c6b) fix(app): apply global caller constants and minor refactors *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T18:48:18+08:00*
- [cb7442f](https://github.com/HafiziRuslan/RasPiAPRS/commit/cb7442f782c942e136d1c443661eae057f57a10e) fix(login): clean up commented blocks and env handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-21T23:19:31+08:00*
- [202883c](https://github.com/HafiziRuslan/RasPiAPRS/commit/202883ccb1fa20cc53aa8d1df164a24e35911613) fix(data): handle GPSD TPV mode properly in dict_stream retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-21T02:30:05+08:00*
- [b1c8c21](https://github.com/HafiziRuslan/RasPiAPRS/commit/b1c8c2191008e3136e1e1ed43eb1cbe8de1c1720) fix(ais): adjust position sending logic to respect gpsd and beaconing flags *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T21:21:43+08:00*
- [bc7355c](https://github.com/HafiziRuslan/RasPiAPRS/commit/bc7355cb1fe1660eee156a8eb33f64435314cdc7) fix(main): simplify should_send_position logic and adjust beacon flow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T20:11:45+08:00*
- [cd54ca6](https://github.com/HafiziRuslan/RasPiAPRS/commit/cd54ca65edd1380bb8895e8c2fd8007fc4957e94) fix(timing): normalize spacing and minor formatting across main module *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T06:28:56+08:00*
- [3e032f1](https://github.com/HafiziRuslan/RasPiAPRS/commit/3e032f173a0a0c78b6afa7aa8113f87bb2b7b0f6) fix(main): propagate exit code on error in entrypoint *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:31:13+08:00*
- [2140998](https://github.com/HafiziRuslan/RasPiAPRS/commit/2140998f35d97bb932fd5fb3ad16de0ecb08ce77) fix(main): cast coordinates and prefer gps data when valid *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T05:18:36+08:00*
- [e4a5118](https://github.com/HafiziRuslan/RasPiAPRS/commit/e4a51180f5016a613a7fdc00b8679b956c2cfc20) fix(main): use float zeros for gps fallback values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T04:21:29+08:00*
- [6404d8b](https://github.com/HafiziRuslan/RasPiAPRS/commit/6404d8b593c11f18ff9aecc73108f77c87228145) fix(troubleshoot): check /var/tmp instead of /tmp for writability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T04:04:58+08:00*
- [8656b76](https://github.com/HafiziRuslan/RasPiAPRS/commit/8656b7669db260054e2972316750200621de367b) fix(main): run uv commands as dedicated user *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T01:48:22+08:00*
- [b4bb5fe](https://github.com/HafiziRuslan/RasPiAPRS/commit/b4bb5fe66d6193a32303163c5c3346645473b6d5) fix(unit tests): update osinfo expectations for debian 13 and kernel 6.12 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:52:57+08:00*
- [c8c3984](https://github.com/HafiziRuslan/RasPiAPRS/commit/c8c3984f1480b2a893e1885f3cdef0e12df03759) fix(tests): update OS info expectations for new Raspbian 12 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:48:32+08:00*
- [95e9ff5](https://github.com/HafiziRuslan/RasPiAPRS/commit/95e9ff5dc443afdf95c11ab0d16030cc85c4e4c6) fix(main): robust osinfo and mmdvm parsing from config files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:48:05+08:00*
- [25e17bc](https://github.com/HafiziRuslan/RasPiAPRS/commit/25e17bc0f4c5e4dcd8e5f9406c221ff19460dec5) fix(main): adjust speed and OS parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:17:21+08:00*

### 🚜 Refactor in beta7

- [09426b2](https://github.com/HafiziRuslan/RasPiAPRS/commit/09426b298afda6b8cff7fe9adae12128c690ef38) refactor(main): integrate APRSSender and async gps fallback *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T03:02:40+08:00*
- [fc5019a](https://github.com/HafiziRuslan/RasPiAPRS/commit/fc5019a5440bf6d4b717d404615a78fec8e3225f) refactor(sync): unify task processing loop and return values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-23T02:47:19+08:00*
- [8852aa5](https://github.com/HafiziRuslan/RasPiAPRS/commit/8852aa5059dbbb0e16780f0c5ee32bb4c5d81944) refactor(main): integrate scheduled message handler into loop and init *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-22T20:48:50+08:00*
- [8cfc5c4](https://github.com/HafiziRuslan/RasPiAPRS/commit/8cfc5c4c4c7e6174ecd335f93a2431ce9e5bc6df) refactor(main): streamline sequence and timer usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T06:19:18+08:00*
- [42d0039](https://github.com/HafiziRuslan/RasPiAPRS/commit/42d00393e710684b327b09f5cfb8c71edc10e937) refactor(main): implement APRS/Telegram live location and smarter sending logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-18T02:01:34+08:00*

### ⚙️ Miscellaneous Tasks in beta7

- [4d1940e](https://github.com/HafiziRuslan/RasPiAPRS/commit/4d1940eca11f79059a4f9facc853a385c145e3fc) chore(main): switch temporary dir from /tmp to /var/tmp for raspiaprs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-20T04:01:41+08:00*

---

## [beta6] - (2026-02-16T12:09:17+08:00)

- 45 commit(s) contributed to the release.
- 27 day(s) passed between releases.

### 🚀 Features in beta6

- [3534e13](https://github.com/HafiziRuslan/RasPiAPRS/commit/3534e134888b89a133f7c792086d931725466416) feat(.gitattributes): add python repo attributes and line endings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-15T01:59:35+08:00*
- [8432229](https://github.com/HafiziRuslan/RasPiAPRS/commit/8432229bce24a9ecf315cf2028c6f6e7279d6100) feat(sbom): update sbom metadata and add root project property *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-11T16:43:41+08:00*
- [1e1b4d8](https://github.com/HafiziRuslan/RasPiAPRS/commit/1e1b4d8a22b3d2c81336052d8f7426dfe4e326ce) feat(config): update env sample references to .env.sample *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-02T00:51:18+08:00*
- [a98740b](https://github.com/HafiziRuslan/RasPiAPRS/commit/a98740b057b40e68657951330e173aeadd543364) feat(troubleshoot): add raspi aprs troubleshooting script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-02T00:38:55+08:00*
- [226b05f](https://github.com/HafiziRuslan/RasPiAPRS/commit/226b05f3d1a51a862dd719105da1608bce3f0227) feat(logging): enable verbose app logging and adjust rotation policy *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-01T23:38:37+08:00*
- [979f2ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/979f2ff8b5d1490adece7ec0ed67ec474c5b5854) feat(main): support gps env fallback on gps failure *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-01T03:13:02+08:00*
- [6f212a7](https://github.com/HafiziRuslan/RasPiAPRS/commit/6f212a796edb5520b7d0896d0eba49f137bc4d80) feat(main): add address format option and tg-friendly output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-29T11:41:17+08:00*
- [567f3fb](https://github.com/HafiziRuslan/RasPiAPRS/commit/567f3fb682c30fdda1ae5cb22a922be8eb8e59d1) feat(config): enable verbose logs for key libs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-27T02:03:15+08:00*
- [bd97f23](https://github.com/HafiziRuslan/RasPiAPRS/commit/bd97f23c178c1fdafd6c937fc17e6743b42ecdf1) feat(pylock): update python-telegram-bot to 22.6 across repos *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-26T15:35:18+08:00*
- [538e7a1](https://github.com/HafiziRuslan/RasPiAPRS/commit/538e7a14039a7d3d4a901ae33053357f93c651fd) feat(config): migrate python formatting improvements in main.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-23T01:17:28+08:00*
- [01ca9f9](https://github.com/HafiziRuslan/RasPiAPRS/commit/01ca9f99e14fb6fc0ca98902d633f5b58c78979a) feat(readme): standardize clone command path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-22T04:02:38+08:00*
- [4b07442](https://github.com/HafiziRuslan/RasPiAPRS/commit/4b074421bfe0710652accb58ee1f1e963826ef65) feat(main): add level-based log file filtering *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T20:59:17+08:00*
- [3d5e5d2](https://github.com/HafiziRuslan/RasPiAPRS/commit/3d5e5d2eb0f15ea9b2182d1cb82553f4242befd5) feat(main): add lock, notifications, and restart logic to script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T20:45:24+08:00*
- [f52bd06](https://github.com/HafiziRuslan/RasPiAPRS/commit/f52bd06c47ef121a819b22c67e5a42b1dc64abd5) feat(workflows): enable scheduled releases and publish on push *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T19:52:03+08:00*

### 🐛 Bug Fixes in beta6

- [c7089ba](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7089bac7003f78c309078acecf6e85ae454d700) fix(main): simplify uv sync args when online *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-16T12:09:17+08:00*
- [e7a9c22](https://github.com/HafiziRuslan/RasPiAPRS/commit/e7a9c22992713934fbf8e3a15b9a68efa4335dfc) fix(main): ensure timestamp formatting when gps is available *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T22:22:28+08:00*
- [51d7b68](https://github.com/HafiziRuslan/RasPiAPRS/commit/51d7b6896c996ccb58e1ddcf2288df59ba65e5dd) fix(main): propagate gps_data through status flow and gps fetch *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T21:40:34+08:00*
- [c7b6688](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7b66884384ae6c334c70985bc1b5c078757aeeb) fix(**main**): ensure sats is string when appending status *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T21:32:47+08:00*
- [f74af4c](https://github.com/HafiziRuslan/RasPiAPRS/commit/f74af4c3dd69b3f5673386be9080c9f7a4b4f48e) fix(main): improve gpsd client usage and retry behavior *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T19:02:35+08:00*
- [cf87484](https://github.com/HafiziRuslan/RasPiAPRS/commit/cf87484b3b0e74332f6c96a074a9bb039c223e9c) fix(main): clarify gpsd error logs and adjust retry timing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T18:51:45+08:00*
- [0508fbc](https://github.com/HafiziRuslan/RasPiAPRS/commit/0508fbc89b72fc0f3643cfcb89d152caa52e0817) fix(main): enhance logging format and reduce log file size *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T18:46:51+08:00*
- [464bb9e](https://github.com/HafiziRuslan/RasPiAPRS/commit/464bb9e4439928a89396ab3f8ed1b3a89b9fb346) fix(main): adjust timing for header transmission *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T08:56:02+08:00*
- [f353ae7](https://github.com/HafiziRuslan/RasPiAPRS/commit/f353ae77f28a71bcb6e8c5cae08c8f80aba7d94b) fix(data): adjust timer wrap to 86400 seconds *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T08:55:19+08:00*
- [d210904](https://github.com/HafiziRuslan/RasPiAPRS/commit/d210904988f46bbb1fdd6f8e3350567959d4d2f6) fix(gps): broaden exception handling in gps data fetch *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-04T08:46:19+08:00*
- [eda33ec](https://github.com/HafiziRuslan/RasPiAPRS/commit/eda33ec828c441a2b0d9b680824375c19807ddc2) fix: make troubleshoot executeable *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-02T00:57:08+08:00*
- [c1cb5ad](https://github.com/HafiziRuslan/RasPiAPRS/commit/c1cb5adbbfedf09385eac0ce5724efc15bf656e3) fix(main): enhance env handling and startup checks *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-02T00:49:42+08:00*
- [09968ec](https://github.com/HafiziRuslan/RasPiAPRS/commit/09968eca6fa04a3691f0aa4ce1525725a5d59ffd) fix(troubleshoot): improve env var parsing from .env *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-02T00:49:22+08:00*
- [3a3166b](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a3166bf58f4e8812a2995ede133d78778ff58ea) fix(toml): remove unused deps and update psutil version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-02T00:14:39+08:00*
- [c98b797](https://github.com/HafiziRuslan/RasPiAPRS/commit/c98b7976f73349a470820dc1b1eac6aee6cecb8b) fix(main): simplify telegram message data construction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-01T23:55:54+08:00*
- [e57e975](https://github.com/HafiziRuslan/RasPiAPRS/commit/e57e9751e75507eca2eacc59899f77785574b807) fix(main): ensure gps functions return default values on failure *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-01T23:44:46+08:00*
- [542fbe9](https://github.com/HafiziRuslan/RasPiAPRS/commit/542fbe9806f5c6bb3da0d5f4a646d61049491e3e) refactor(main): normalize return types to tuples consistently *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-02-01T03:01:33+08:00*
- [048aebc](https://github.com/HafiziRuslan/RasPiAPRS/commit/048aebc0d1fc9093c73e799c2c1dad4292c65b05) fix(add-address-format): refactor address formatting for status messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-29T10:41:57+08:00*
- [352945e](https://github.com/HafiziRuslan/RasPiAPRS/commit/352945e982d9ea3c8365712af10d0a72c96882d9) fix(endpoint): adjust near address formatting in send_status *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-29T10:23:23+08:00*
- [278945b](https://github.com/HafiziRuslan/RasPiAPRS/commit/278945b7e41973a427902647c0f93296964aa1b5) fix(print): adjust log level in console handler *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-27T02:21:18+08:00*
- [3a059aa](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a059aabde3f96b7ec5b50ac3720045755fb1aa8) fix(logging): reduce verbosity in main.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-27T02:20:27+08:00*
- [7cf9267](https://github.com/HafiziRuslan/RasPiAPRS/commit/7cf926758c956a25e02cf70f8388b34aacd949f9) fix(logging): raise log level to debug in main.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-27T02:05:03+08:00*
- [e3cfd46](https://github.com/HafiziRuslan/RasPiAPRS/commit/e3cfd46b1de2619020aba85b1683a2f0a26150e6) fix(tests): adjust mocking in unit test for osinfo output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-23T01:21:13+08:00*
- [3ec30e2](https://github.com/HafiziRuslan/RasPiAPRS/commit/3ec30e24038d13e2947bd34f697befdf25ed8738) fix(osinfo): adjust osinfo formatting for ID_LIKE, DEBIAN_VERSION_FULL, and kernel string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-23T01:08:32+08:00*
- [e0b7dfc](https://github.com/HafiziRuslan/RasPiAPRS/commit/e0b7dfcd447dafd2b6cbf0a1201760d664d9c861) fix(main): rename location_id to loc_msg_id in telegram logger *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T20:20:12+08:00*
- [e44f604](https://github.com/HafiziRuslan/RasPiAPRS/commit/e44f604f3cd5c755889d5e17028d72709086bf2d) fix(module): correct live_period type in telegram logger *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T20:17:30+08:00*
- [d0ee483](https://github.com/HafiziRuslan/RasPiAPRS/commit/d0ee483163ebf3e92300465de730af8a7101e28a) fix(main): comment out forced filter during ais connect *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T20:06:26+08:00*
- [877c20d](https://github.com/HafiziRuslan/RasPiAPRS/commit/877c20daa71ab5e9478ecb2d85f0bc1182e243b9) fix(timeline): adjust live_period values in telegram location updates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T20:05:49+08:00*

### 🚜 Refactor in beta6

- [1b906d1](https://github.com/HafiziRuslan/RasPiAPRS/commit/1b906d11b746b1dc5111300760f1333da078a2b8) refactor(main): simplify and guard format_address *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-29T11:47:11+08:00*

### 📚 Documentation in beta6

- [4db6e22](https://github.com/HafiziRuslan/RasPiAPRS/commit/4db6e227c17685e4b301bfab3d70f1dd68ec7c2d) docs(readme): update dependencies and script usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-29T00:26:38+08:00*

### ⚙️ Miscellaneous Tasks in beta6

- [ede0894](https://github.com/HafiziRuslan/RasPiAPRS/commit/ede08940ad592b247acaea07c452e0db4baa2e92) chore(main): remove stale lock handling from startup script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-23T03:28:05+08:00*

---

## [beta5] - (2026-01-20T08:43:15+08:00)

- 130 commit(s) contributed to the release.
- 20 day(s) passed between releases.

### 🚀 Features in beta5

- [1b9689c](https://github.com/HafiziRuslan/RasPiAPRS/commit/1b9689c78a6a50cefbdff98e7bf5ef2b6e258014) feat(main): update apt package list to include wget *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T08:41:29+08:00*
- [94f2885](https://github.com/HafiziRuslan/RasPiAPRS/commit/94f288522e66e1d8ea4ea46f51727e732c68b05f) feat(metrics): include updated metrics diagram *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T08:41:19+08:00*
- [d777910](https://github.com/HafiziRuslan/RasPiAPRS/commit/d777910748ac5dceb3e498abda818cb3ac8cef04) feat(github): add gitea mirror job to push to Gitea in workflows *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T08:03:07+08:00*
- [0fbf026](https://github.com/HafiziRuslan/RasPiAPRS/commit/0fbf026c190901ec8ecf02f3097f47e60909266b) feat(readme): update mirror repos and env file guidance *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T07:57:34+08:00*
- [db3c104](https://github.com/HafiziRuslan/RasPiAPRS/commit/db3c104d81743875cdf555aa3cd36eac6c759c67) feat(sync): rename workflow file and adjust trigger *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T02:35:07+08:00*
- [1f1b04d](https://github.com/HafiziRuslan/RasPiAPRS/commit/1f1b04dd8c3bb472b23212545924a4426c2179cf) feat(header): add tg_logger support to header sending *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T12:05:57+08:00*
- [460ef5e](https://github.com/HafiziRuslan/RasPiAPRS/commit/460ef5e0d0fa3c6552f540cdeb530f33d13f35d5) feat(main): update APRS header labels for clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T11:26:02+08:00*
- [4b36dc0](https://github.com/HafiziRuslan/RasPiAPRS/commit/4b36dc01c097a6a6b3a650df0ec9b51192af1cd6) feat(telegram): implement asynchronous logging and retry logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T11:40:58+08:00*
- [b421339](https://github.com/HafiziRuslan/RasPiAPRS/commit/b421339da4af507c315c94c48e643957c0ffa1c2) feat(runner): implement max retry limit for failures *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T04:05:00+08:00*
- [16ec5b2](https://github.com/HafiziRuslan/RasPiAPRS/commit/16ec5b2a970782a519c63395c389fc5f582f0885) feat(telegram): implement live location updates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T22:36:02+08:00*
- [ce357ee](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce357ee4d68677d0c25709e0c63aafac81122161) feat(aprs): expose aprs symbol descriptions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T21:25:41+08:00*
- [cb5db0a](https://github.com/HafiziRuslan/RasPiAPRS/commit/cb5db0afc382bc05187c9d99435563e4867116df) feat(scripts): enhance robustness and update mechanism *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T13:46:24+08:00*
- [78f38f1](https://github.com/HafiziRuslan/RasPiAPRS/commit/78f38f10f516e170317c6d13a20d3baa23eddb1c) feat(reporting): include aprs symbol in telegram message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T12:00:17+08:00*
- [2b3e69d](https://github.com/HafiziRuslan/RasPiAPRS/commit/2b3e69de7fe18e4d1fcc11e8bec08be16be7d850) feat(aprs): implement smart beaconing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-05T01:46:31+08:00*
- [d29ca30](https://github.com/HafiziRuslan/RasPiAPRS/commit/d29ca30f2141964e349e531140cd74ff615e6d85) feat(gps): return detailed used and unused satellite counts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-04T00:43:59+08:00*
- [51bd574](https://github.com/HafiziRuslan/RasPiAPRS/commit/51bd5745ea65ec7de1187fc16211b7fb45e2993b) feat(config): add smartbeaconing parameters for turn detection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T22:03:59+08:00*
- [e840ba0](https://github.com/HafiziRuslan/RasPiAPRS/commit/e840ba0e293e6d2d7bdda88152cb56af811fc1f5) feat(telegram): include accuracy and heading in location reports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T03:58:20+08:00*
- [592d867](https://github.com/HafiziRuslan/RasPiAPRS/commit/592d86712a51ce70fcd05647aad282f5c7b85b19) chore(logging): add commented log handler option *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T23:35:25+08:00*
- [ccb602e](https://github.com/HafiziRuslan/RasPiAPRS/commit/ccb602ed2fe529ab13a6e5fc3508a72a37d1df1f) feat(geodata): prioritize suburb when determining location area *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T23:32:04+08:00*
- [4a3072d](https://github.com/HafiziRuslan/RasPiAPRS/commit/4a3072da116e6a8db498054f0fadf1ff1df43942) feat(location): implement reverse geocoding for status updates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T19:13:14+08:00*

### 🐛 Bug Fixes in beta5

- [156f98b](https://github.com/HafiziRuslan/RasPiAPRS/commit/156f98b0d899d5a0ee64e0032b1615c6160b6082) docs(Readme): adjust metrics example and add installation notes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T08:43:15+08:00*
- [15e66ee](https://github.com/HafiziRuslan/RasPiAPRS/commit/15e66ee9484a6cb43887ae651592f09f698960ee) fix(module): retry ais connection on status error *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T03:21:48+08:00*
- [033456b](https://github.com/HafiziRuslan/RasPiAPRS/commit/033456b2f167c5bc58c5e7d4d20b5fe95ce053fa) fix(main): adjust telegram header formatting for math inline spacing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T14:34:55+08:00*
- [ff08da0](https://github.com/HafiziRuslan/RasPiAPRS/commit/ff08da0ae36a5748a42bddfd3c79c6adab089767) fix(main): correct subfield extraction in send_header *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T14:32:45+08:00*
- [211b259](https://github.com/HafiziRuslan/RasPiAPRS/commit/211b259367de4e03551455fba3a237a2ea47b9f1) fix(main): simplify header field extraction for tg message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T14:23:50+08:00*
- [eb6197f](https://github.com/HafiziRuslan/RasPiAPRS/commit/eb6197f71f48fe373cdfd5efdb0e2a4aff363407) fix(main): adjust header parsing for tg head construction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T12:17:17+08:00*
- [bc4e1ef](https://github.com/HafiziRuslan/RasPiAPRS/commit/bc4e1efa6135cf78fa0ffa0b195369c582210e14) fix(telegram telemetry): adjust gpssat payload and gps seen handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T12:14:08+08:00*
- [5fe2b52](https://github.com/HafiziRuslan/RasPiAPRS/commit/5fe2b5218f1471818d828c6134a64794bde5126d) fix(main): correct GPS label in telemetry when GPSD enabled *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T11:30:31+08:00*
- [20bd3a6](https://github.com/HafiziRuslan/RasPiAPRS/commit/20bd3a6c42c8592cf447e9ba0f021d8ae4fa3fcd) fix(main): adjust status message spacing in telegram status update *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-19T11:23:18+08:00*
- [1183822](https://github.com/HafiziRuslan/RasPiAPRS/commit/1183822e068664ac31c99e689b4823abcc91d9bc) fix(gps): improve stationary detection logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T13:37:15+08:00*
- [771093d](https://github.com/HafiziRuslan/RasPiAPRS/commit/771093d5aaa011c86f1727859a35e486fa3ecc7c) chore(config): increase ruff line length limit *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T12:14:42+08:00*
- [5d24e4a](https://github.com/HafiziRuslan/RasPiAPRS/commit/5d24e4a609c9d0cc4fd35f3ab26dbb47dbd287c9) fix(gpsd): implement connection retry mechanism *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T10:00:32+08:00*
- [a2f0fe2](https://github.com/HafiziRuslan/RasPiAPRS/commit/a2f0fe267abf98d8f7b59fbed50fe7b22365f7ba) fix(metrics): use 15 minute average for cpu load *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T00:12:45+08:00*
- [2a59cc4](https://github.com/HafiziRuslan/RasPiAPRS/commit/2a59cc46e7c62ca4004983cb857f52ecb792cd65) fix(aprs_symbols): correct typo in rail symbol description *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T21:49:13+08:00*
- [32e8a7e](https://github.com/HafiziRuslan/RasPiAPRS/commit/32e8a7e94acb0ac6e6e0c240d052abd1ef6b653f) fix(aprs): handle symbols with parenthetical descriptors *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T21:43:00+08:00*
- [2d8b364](https://github.com/HafiziRuslan/RasPiAPRS/commit/2d8b3648110d944e326d68c7fd167e3ed2a533de) fix(aprs): pad callsign in header messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-15T00:49:09+08:00*
- [f85f24c](https://github.com/HafiziRuslan/RasPiAPRS/commit/f85f24c27d698e9e43b05561727972c7ff77fc2f) fix(config): prevent appending -0 ssid to aprs call *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-15T00:12:30+08:00*
- [92f60cb](https://github.com/HafiziRuslan/RasPiAPRS/commit/92f60cbe306c88e113a84a83da535af501957ce4) fix(gps): fetch gps position only if enabled *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T23:25:29+08:00*
- [dd0ae0f](https://github.com/HafiziRuslan/RasPiAPRS/commit/dd0ae0f0fce8a7f2f0c0c6e741d01031e9e63a2c) fix(position): correctly check for positive speed *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T03:08:10+08:00*
- [2390086](https://github.com/HafiziRuslan/RasPiAPRS/commit/2390086d4f298bfb751e96c39c3129aa56be9b2f) fix(beaconing): ensure stationary beacon is sent periodically *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T02:48:36+08:00*
- [83bffc2](https://github.com/HafiziRuslan/RasPiAPRS/commit/83bffc24738512594a98ee031b5b382346d40f7c) fix(smartbeaconing): ensure correct rate calculation when speed is zero *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T02:35:45+08:00*
- [f532d0f](https://github.com/HafiziRuslan/RasPiAPRS/commit/f532d0f3f44b0381c22a4c0f6a8ebdd9395ba759) fix(aprs): exclude movement data if speed is zero *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T00:56:26+08:00*
- [043c1ac](https://github.com/HafiziRuslan/RasPiAPRS/commit/043c1acfa1832ce901169699c5325310ecd8148a) test(gps): use proper python boolean constant *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-04T00:47:08+08:00*
- [9b72e26](https://github.com/HafiziRuslan/RasPiAPRS/commit/9b72e264bb8090c6bf4e92dd45a23cff0a7e5cdb) fix(connection): remove unnecessary await on recursive call *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T21:09:55+08:00*
- [41bb00f](https://github.com/HafiziRuslan/RasPiAPRS/commit/41bb00f951df165174a2d318f94e8514a1767983) fix(aprs): retry sending data after connection loss *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T20:56:28+08:00*
- [788ed0a](https://github.com/HafiziRuslan/RasPiAPRS/commit/788ed0a7e0e8f73f7978b724b1620dd6d02d9b29) fix(telemetry): adjust disk usage reporting unit *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T05:57:52+08:00*
- [28358dd](https://github.com/HafiziRuslan/RasPiAPRS/commit/28358dd626479ce6e219728b7cc5e3c45b905a0f) fix(utils): use singular unit for uptime calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T05:50:52+08:00*
- [8be7552](https://github.com/HafiziRuslan/RasPiAPRS/commit/8be755291c8a1b5c8c35d06bc2c373ab5c3a55a4) fix(beaconing): correct speed threshold boundary logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T22:03:17+08:00*
- [6886389](https://github.com/HafiziRuslan/RasPiAPRS/commit/688638989e2405f93bbb27d5bb31611cfe76bd71) fix(gps): use correct key for altitude retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T15:02:37+08:00*
- [fa5a682](https://github.com/HafiziRuslan/RasPiAPRS/commit/fa5a682000994b451961a5bd0f2e015538c92e74) fix(gps): prioritize magnetic track for course data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T11:49:03+08:00*
- [01ad099](https://github.com/HafiziRuslan/RasPiAPRS/commit/01ad099876055865eda3581ac9cce142b4844146) fix(gps): use correct key for course data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T11:44:26+08:00*
- [2c39fdc](https://github.com/HafiziRuslan/RasPiAPRS/commit/2c39fdc0ea941075ecd090a11781df658ea38422) docs(security): update security policy contact information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T04:17:03+08:00*
- [a409ef8](https://github.com/HafiziRuslan/RasPiAPRS/commit/a409ef8f2488c9a0b2f7c1f769ef0af31bd21400) fix(gps): include accuracy in debug logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T04:03:45+08:00*
- [bc70c01](https://github.com/HafiziRuslan/RasPiAPRS/commit/bc70c01860bd5b23bdab89835bafe24d07981373) fix(gps): check fix mode before processing TPV reports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T03:43:12+08:00*
- [fa1d60b](https://github.com/HafiziRuslan/RasPiAPRS/commit/fa1d60b4acf855903b4f0a46ad861067a98bfb40) fix(rate-calc): ensure valid range for rate randomization *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T01:35:22+08:00*
- [7fcbc03](https://github.com/HafiziRuslan/RasPiAPRS/commit/7fcbc034a081b459b117cdaa5ee83c802d33f9ff) Potential fix for code scanning alert no. 2: Workflow does not contain permissions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:27:18+08:00*
- [7305ce5](https://github.com/HafiziRuslan/RasPiAPRS/commit/7305ce55b1f429903658dd2aef439c9372b4c437) Potential fix for code scanning alert no. 6: Clear-text logging of sensitive information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:26:25+08:00*
- [88abe18](https://github.com/HafiziRuslan/RasPiAPRS/commit/88abe186366f9d82ff973cb9642fdaa091e47d43) Potential fix for code scanning alert no. 3: Workflow does not contain permissions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:24:37+08:00*
- [b95e8ca](https://github.com/HafiziRuslan/RasPiAPRS/commit/b95e8ca0e89fa4390790e5f9371d640ee30b5453) Potential fix for code scanning alert no. 5: Clear-text logging of sensitive information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:22:51+08:00*
- [4d9d64c](https://github.com/HafiziRuslan/RasPiAPRS/commit/4d9d64cfa682af014d4f29beb8b675f40df109c2) Potential fix for code scanning alert no. 4: Clear-text logging of sensitive information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:19:29+08:00*

### 🚜 Refactor in beta5

- [ce7e411](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce7e411d6b4a5fd87d54102597109b75ede12f59) refactor(beacon): improve log message clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T13:39:36+08:00*
- [698e357](https://github.com/HafiziRuslan/RasPiAPRS/commit/698e357313df811a81e8b5d725bff1d0f886c9ab) refactor(telegram): adjust live location period *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T09:43:02+08:00*
- [53e343b](https://github.com/HafiziRuslan/RasPiAPRS/commit/53e343bed081ca93b1d3b4537d370360f7a158df) refactor(structure): move core files into src directory *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T03:56:22+08:00*
- [fbab8eb](https://github.com/HafiziRuslan/RasPiAPRS/commit/fbab8eb1fcc8aef9473e149224754324f5d19705) refactor(symbols): move symbol handler into modules directory *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T03:32:42+08:00*
- [9081ce9](https://github.com/HafiziRuslan/RasPiAPRS/commit/9081ce9075f953bde2c66280b8cc41ac855702ef) refactor(aprs): standardize aprs symbol description parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T00:30:45+08:00*
- [e9ab05b](https://github.com/HafiziRuslan/RasPiAPRS/commit/e9ab05be61fcb173945afde1f41162d0c7af09e0) refactor(logger): shorten variable names in telegram calls *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T23:43:43+08:00*
- [0da5333](https://github.com/HafiziRuslan/RasPiAPRS/commit/0da5333e8eec45099c0d121e131b47b599e6cf27) refactor(symbols): simplify symbol key generation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T23:01:39+08:00*
- [539accd](https://github.com/HafiziRuslan/RasPiAPRS/commit/539accd3bac6104418b37a7a61cb3cee15cbed8d) test(unit): refactor and modernize unit test suite *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T22:50:35+08:00*
- [7331724](https://github.com/HafiziRuslan/RasPiAPRS/commit/733172408d6d205beff5629663a8f05921a1d7d4) refactor(aprs): group speed-dependent logic in send_position *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T19:40:12+08:00*
- [a73e559](https://github.com/HafiziRuslan/RasPiAPRS/commit/a73e559349e8b7c98672ca8bc40f2f86c13798fa) refactor(speed): replace speed comparison > 0 with != 0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T11:36:06+08:00*
- [f5466e6](https://github.com/HafiziRuslan/RasPiAPRS/commit/f5466e6bf01a1c993667d2f15842ae3fb2440f5a) refactor(aprs): simplify aprs header formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-15T00:33:00+08:00*
- [ed25fef](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed25fef3318ccac2f16c2397ddf118163d7f274d) refactor(config): standardize default coordinate values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-12T17:06:41+08:00*
- [76e0f4b](https://github.com/HafiziRuslan/RasPiAPRS/commit/76e0f4b2591d46d337c8fde53c608bd4468d1622) refactor(gps): restructure stalled gps check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-07T21:14:13+08:00*
- [5e82f3c](https://github.com/HafiziRuslan/RasPiAPRS/commit/5e82f3c69bb17fc4d95cc664846b9cbd2e9f1b71) refactor(logging): implement robust file and rotating logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-07T21:03:34+08:00*
- [ed0cfb5](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed0cfb58648bbd71bd995afdcaa0565ade565d3d) refactor(core): simplify position update logic and cleanup comments *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T10:55:04+08:00*
- [347334f](https://github.com/HafiziRuslan/RasPiAPRS/commit/347334f00c98256e468999ea6a026b8e96a667f4) refactor(main): use critical level for top level exceptions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T03:01:01+08:00*
- [d16e628](https://github.com/HafiziRuslan/RasPiAPRS/commit/d16e6284782de76f9add97bd63a8fe9976219472) refactor(main): remove unused imports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T02:59:31+08:00*
- [a460b1e](https://github.com/HafiziRuslan/RasPiAPRS/commit/a460b1ead674ee34915f466d472de989dfabb524) refactor(beaconing): rename position update flag *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T02:57:06+08:00*
- [790da33](https://github.com/HafiziRuslan/RasPiAPRS/commit/790da33f410b2a33546052a7b6c894b1c67bcf56) refactor(gps): standardize gps status terminology *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T06:19:38+08:00*
- [5a37be9](https://github.com/HafiziRuslan/RasPiAPRS/commit/5a37be9bcb8185397864323d0ca08d3436d4e75d) refactor(telemetry): use binary units for size reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T06:14:30+08:00*
- [eea7adf](https://github.com/HafiziRuslan/RasPiAPRS/commit/eea7adf0fd12f6d990a3e1e73fae452080bd4836) refactor(telemetry): standardize memory usage reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T06:13:24+08:00*
- [66bbbde](https://github.com/HafiziRuslan/RasPiAPRS/commit/66bbbded6dc10c9f821f7a1b517f81c9b7c6580f) refactor(reporting): allow finer granularity for uptime display *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T06:03:24+08:00*
- [306fcd5](https://github.com/HafiziRuslan/RasPiAPRS/commit/306fcd50b6aaf86412fde8bd45b97cd5c5f71ccf) refactor(telemetry): standardize disk usage handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T05:46:29+08:00*
- [f86d9eb](https://github.com/HafiziRuslan/RasPiAPRS/commit/f86d9eb9899388f45f82151f7c978cfaf6e8cec8) refactor(utils): use natural delta for uptime display *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T03:16:36+08:00*
- [b9bea71](https://github.com/HafiziRuslan/RasPiAPRS/commit/b9bea71a2af4e547c2b6f05d92ac763193cbb257) refactor(gps): remove gps accuracy tracking *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T04:13:10+08:00*
- [e16804f](https://github.com/HafiziRuslan/RasPiAPRS/commit/e16804f5dd0e9deef72732ecd2f415bb8154c7ef) refactor(utils): clarify speed conversion function name *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T03:45:51+08:00*
- [4d07055](https://github.com/HafiziRuslan/RasPiAPRS/commit/4d070556d464ba52cc26a6eb686091f36b6e0f52) refactor(output): simplify number formatting in position message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T02:05:30+08:00*
- [7844426](https://github.com/HafiziRuslan/RasPiAPRS/commit/7844426e084282e3953db420c827e6758711d651) refactor(location): simplify address area extraction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T01:37:15+08:00*
- [1cae69a](https://github.com/HafiziRuslan/RasPiAPRS/commit/1cae69a8c2779b8eae2283a96e0a830f513dbccb) refactor(address): simplify logic for determining location area *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T00:14:42+08:00*
- [92e00bc](https://github.com/HafiziRuslan/RasPiAPRS/commit/92e00bc9ba52c72c95173d263775ec8601605d31) refactor(paths): simplify temporary file paths *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T19:52:41+08:00*
- [c3f243c](https://github.com/HafiziRuslan/RasPiAPRS/commit/c3f243ce73f15a57bbfcde9ec8daa93469717460) perf(nominatim): implement local cache for address lookups *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T19:45:34+08:00*

### 📚 Documentation in beta5

- [3f11dff](https://github.com/HafiziRuslan/RasPiAPRS/commit/3f11dffa8eb8b927819f88e51784d948c8211f16) chore(misc): remove deprecated APRS symbol tables PDF *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-20T08:39:02+08:00*
- [c7bf6a7](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7bf6a74f5783d2bc5ef750184010fee0d3192d9) docs(symbols): clarify submarine overlay description *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T21:48:19+08:00*
- [3ca7eaf](https://github.com/HafiziRuslan/RasPiAPRS/commit/3ca7eafcbb5c3bbd3ccde42825212987aecece5a) docs(aprs_symbols): clarify symbol descriptions for improved readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T21:47:11+08:00*
- [69274bb](https://github.com/HafiziRuslan/RasPiAPRS/commit/69274bb9c916d9e5ededf589a6464e78eb7b45ad) docs(aprs): add symbol table reference pdf *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-15T00:25:12+08:00*
- [fe22bf6](https://github.com/HafiziRuslan/RasPiAPRS/commit/fe22bf6efef70cee20f38bc98ac84554b7e0e299) docs(policy): add security policy document *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T03:45:59+08:00*

### ⚡ Performance in beta5

- [18256f6](https://github.com/HafiziRuslan/RasPiAPRS/commit/18256f6f5412c003ada9317a8b104ebd60acf9c3) perf(status): prevent sending duplicate status updates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T08:43:21+08:00*
- [2887b51](https://github.com/HafiziRuslan/RasPiAPRS/commit/2887b51483a26c4dc701797c08653c0d1708ebe1) perf(loop): initialize beaconing components once *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T23:24:07+08:00*
- [9196644](https://github.com/HafiziRuslan/RasPiAPRS/commit/91966444b616cdca4d1916d3188e1d241c43917d) perf(runtime): decrease script restart delay *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T01:45:15+08:00*

### 🎨 Styling in beta5

- [0f315df](https://github.com/HafiziRuslan/RasPiAPRS/commit/0f315dff12371729652719e9e3b86b4837883434) style(formatting): improve readability of logging calls *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T23:51:35+08:00*
- [ce44ba3](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce44ba392a4d193bb8f4dda2c36e2080c5e3a59a) style(formatting): format code for pep8 compliance *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T22:39:50+08:00*
- [ac1e84c](https://github.com/HafiziRuslan/RasPiAPRS/commit/ac1e84c2e5afcb36e7c042a41bd032395c1a9378) style(config): simplify config repr formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-07T19:27:50+08:00*
- [023d396](https://github.com/HafiziRuslan/RasPiAPRS/commit/023d3968a5a8bfb86bd0982e4bfd5636ff951aaa) style(gps): simplify boolean usage check in tests *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T02:59:17+08:00*
- [d2c4845](https://github.com/HafiziRuslan/RasPiAPRS/commit/d2c48450c75310cb9712953b3fe894da8480f063) style(formatting): standardize python code style *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-03T21:00:49+08:00*
- [fbd0acf](https://github.com/HafiziRuslan/RasPiAPRS/commit/fbd0acf18d72a804cedad0e663fa59973522f12c) style(output): shorten status output labels *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T02:09:27+08:00*

### 🧪 Testing in beta5

- [f30eab4](https://github.com/HafiziRuslan/RasPiAPRS/commit/f30eab42e31cd367a41219b07ac595bd69060608) test(unit): add comprehensive unit tests for main utilities *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-05T01:13:31+08:00*
- [626f3dd](https://github.com/HafiziRuslan/RasPiAPRS/commit/626f3dd590547fe9fac3c6dc77c1ff409a14acc2) test(gps): use correct python length function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-04T00:48:21+08:00*

### ⚙️ Miscellaneous Tasks in beta5

- [4576feb](https://github.com/HafiziRuslan/RasPiAPRS/commit/4576febb211a4880658e9f69cb21749a1a432d27) chore(changelog): hide zero count statistics in changelog *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-18T00:41:33+08:00*
- [677fe4e](https://github.com/HafiziRuslan/RasPiAPRS/commit/677fe4e602edfab82abdd9c37d4f603766d069a4) ci(release): upload aprs_symbols.py artifact *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T23:04:32+08:00*
- [250da73](https://github.com/HafiziRuslan/RasPiAPRS/commit/250da73a9cfdc8b11fc33fa5654abfc1daa9e675) chore(scripts): clarify update warning message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-17T13:48:15+08:00*
- [6e74b35](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e74b353402658298ddc25a0902d37b15fd67cc4) chore(scripts): explicitly set group ownership *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-15T00:52:34+08:00*
- [2463517](https://github.com/HafiziRuslan/RasPiAPRS/commit/246351748866674d0e2d3bb67f3733a702560054) chore(scripts): manage system dependencies and update logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-08T23:02:01+08:00*
- [114ef57](https://github.com/HafiziRuslan/RasPiAPRS/commit/114ef578badb465abb685f9145d00ff50ee92b93) build(deps): update python dependencies and build metadata *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-07T21:53:15+08:00*
- [cb62672](https://github.com/HafiziRuslan/RasPiAPRS/commit/cb62672d231589d0c1f6453f21b73c696d9c0ad4) chore(logging): set console log level to error *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-07T21:32:02+08:00*
- [1399435](https://github.com/HafiziRuslan/RasPiAPRS/commit/1399435cb061c4026b9061af80407669157a72e5) chore(config): update paths to adhere to fhs standards *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-07T21:18:48+08:00*
- [825412e](https://github.com/HafiziRuslan/RasPiAPRS/commit/825412e64d19c1e9426c40d1e487a381e21b7c29) build(deps): bump certifi from 2025.11.12 to 2026.1.4 *by [@dependabot[bot]](https://github.com/dependabot[bot]) on 2026-01-06T22:07:35+08:00*
- [8d8ceb4](https://github.com/HafiziRuslan/RasPiAPRS/commit/8d8ceb4e0d402ba650214b0c3e2832b4243fd508) build(deps): bump anyio from 4.12.0 to 4.12.1 *by [@dependabot[bot]](https://github.com/dependabot[bot]) on 2026-01-06T22:07:31+08:00*
- [37581d2](https://github.com/HafiziRuslan/RasPiAPRS/commit/37581d2fdbb65ee925b3826143347819cd9b7602) chore(changelog): use iso 8601 format for timestamps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-06T01:01:54+08:00*
- [df47789](https://github.com/HafiziRuslan/RasPiAPRS/commit/df47789cddea2a7ec6cc137fe59f7b0eb89ea2ae) chore(beaconing): adjust inactive rate and enhance debug logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-02T14:09:14+08:00*
- [8607dbb](https://github.com/HafiziRuslan/RasPiAPRS/commit/8607dbb34f254ce7e1ab1b0d94b74f33677509dc) chore(licensing): change license to bsd-3-clause *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:34:43+08:00*
- [ae5d33d](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae5d33dc963e570f34d78dde9f5fc97877991c99) ci(release): remove redundant workflow_run trigger *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:22:24+08:00*
- [7903d35](https://github.com/HafiziRuslan/RasPiAPRS/commit/7903d3522a93c7dc5cdb9dab61431273a29d0a97) chore(automation): configure dependency automation tools *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2026-01-01T01:08:41+08:00*
- [a850558](https://github.com/HafiziRuslan/RasPiAPRS/commit/a8505582735e3e1bbe31343c7b0036a261398285) chore(version): bump raspiaprs version to 0.1b5 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T18:52:15+08:00*
- [74b1f41](https://github.com/HafiziRuslan/RasPiAPRS/commit/74b1f41b7f8692e0490dfc089ab054e2a3302b94) chore(release): prepare for 0.1-beta.5 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T17:14:41+08:00*
- [e33f0e0](https://github.com/HafiziRuslan/RasPiAPRS/commit/e33f0e0443e67918f4031f5a4d85632fa76cc5f8) build(deps): update psutil to 7.2.1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T17:12:11+08:00*

---

## [beta4] - (2025-12-31T17:03:49+08:00)

- 616 commit(s) contributed to the release.

### 🚀 Features in beta4

- [fce254e](https://github.com/HafiziRuslan/RasPiAPRS/commit/fce254e2eb363ef9446159c5368cd022f97b90d1) feat(deps): add geographiclib and geopy dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T02:56:18+08:00*
- [044c0ab](https://github.com/HafiziRuslan/RasPiAPRS/commit/044c0ab72cfd69de89a43a0cdbadedef26710e2a) feat(location): add city lookup for APRS status *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T02:55:41+08:00*
- [1de2a1f](https://github.com/HafiziRuslan/RasPiAPRS/commit/1de2a1f2d18bddcb71077b7356fddf0bbae957de) feat(main): implement latitude/longitude to Maidenhead grid conversion *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T02:34:10+08:00*
- [606df20](https://github.com/HafiziRuslan/RasPiAPRS/commit/606df20aaae6a451d39b2b21f54a4048aff1cc41) feat(aprs): allow using MMDVM callsign as APRS route *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:01:45+08:00*
- [5443caa](https://github.com/HafiziRuslan/RasPiAPRS/commit/5443caa6c2dab648c5df9f23a1a69bd10aa79c01) feat(beaconing): implement zero speed handling and improve logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:25:19+08:00*
- [04ca2a0](https://github.com/HafiziRuslan/RasPiAPRS/commit/04ca2a0a5d852e7fa91c2a39f0199d5903fb1247) feat(main): implement smart beaconing and timer *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T04:31:26+08:00*
- [0a75acc](https://github.com/HafiziRuslan/RasPiAPRS/commit/0a75acc08dab2ffaf651e4c7f57d4e70d77365c8) feat(beacon): implement smart beaconing symbol switching *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:00:22+08:00*
- [5a3f9c5](https://github.com/HafiziRuslan/RasPiAPRS/commit/5a3f9c5baa79ad4569d5ba42658cd2b9e00d7574) feat(config): add smartbeaconing support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T01:40:02+08:00*
- [95d7c44](https://github.com/HafiziRuslan/RasPiAPRS/commit/95d7c44fa76809f3d840d1aa4989e7f04e1c1edd) feat(gps): include speed and course in data extraction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-23T07:23:45+08:00*
- [b966b7b](https://github.com/HafiziRuslan/RasPiAPRS/commit/b966b7b505b8dd31cbfdd22891af770db091d925) feat(gps): add speed and course to position reports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-23T06:47:10+08:00*
- [8295a35](https://github.com/HafiziRuslan/RasPiAPRS/commit/8295a359584cec1ed719e61617186eaeb12b18b1) feat(gps): use gps time for position reports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T18:39:09+08:00*
- [b55aac1](https://github.com/HafiziRuslan/RasPiAPRS/commit/b55aac1efeb360f2cd347fa4e2657889ce435bec) feat(telemetry): add disk usage metric to aprs telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T18:38:33+08:00*
- [55360a3](https://github.com/HafiziRuslan/RasPiAPRS/commit/55360a308af9e8e7aedb2185f0126bf02bcfc49e) feat(telegram): enhance logging with sequence numbers and reply parameters *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T21:28:49+08:00*
- [d3dafae](https://github.com/HafiziRuslan/RasPiAPRS/commit/d3dafae09949bd962cc5a3245add6ddd1ccd90d0) feat(gpsd): enable gpsd functionality with environment variable *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T04:48:48+08:00*
- [82222e6](https://github.com/HafiziRuslan/RasPiAPRS/commit/82222e62a1ea1dfde684dbf29b969c1323c35fac) feat(gpsd): return both used and total satellites *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-12T00:28:06+08:00*
- [e2559bb](https://github.com/HafiziRuslan/RasPiAPRS/commit/e2559bb78eb8482f99e9e05f89e9ac81fc33efa2) feat(gps): add gpsd client for position and satellite data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T18:37:29+08:00*
- [9a49ed2](https://github.com/HafiziRuslan/RasPiAPRS/commit/9a49ed2602c78ccfb463d6f28e31c46da263ceb1) feat(gpsd): enhance GPS data reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T08:23:07+08:00*
- [7817358](https://github.com/HafiziRuslan/RasPiAPRS/commit/7817358fb16cb4e5032babbe82018ea40edb5da2) feat(readme): update installation instructions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T00:22:56+08:00*
- [a92dea9](https://github.com/HafiziRuslan/RasPiAPRS/commit/a92dea9d06b5a2c6dec336e053993af1ef7db6bd) feat(deps): update project dependencies and tooling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T20:28:57+08:00*
- [ef66719](https://github.com/HafiziRuslan/RasPiAPRS/commit/ef66719277d66d019716877636150c2a180f7f06) feat(ci): change changelog file extension to md *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T22:41:13+08:00*
- [ecb7762](https://github.com/HafiziRuslan/RasPiAPRS/commit/ecb7762feb05b806093a163369085a1e87422548) feat(ci): add merge schedule workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:18:39+08:00*
- [e2a22c0](https://github.com/HafiziRuslan/RasPiAPRS/commit/e2a22c0eb5890c7fe234cfd8467157f1235f3f10) feat(ci): add changelog generation workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T02:18:45+08:00*
- [8659f3a](https://github.com/HafiziRuslan/RasPiAPRS/commit/8659f3a9f9239c20042f32601fb7fc07115c8a4f) feat(config): consolidate APRS sleep time and update GPSD settings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-07T11:58:37+08:00*
- [4e3dba8](https://github.com/HafiziRuslan/RasPiAPRS/commit/4e3dba8d29168c6aafb33746ea858991689f6a2c) feat(telegram): enhance telegram message link previews *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T00:57:49+08:00*
- [ca4c11e](https://github.com/HafiziRuslan/RasPiAPRS/commit/ca4c11ef49c4e0371b3b9c43cfde02e3b038df92) feat(telegram): enhance telegram logging with location support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T00:54:29+08:00*
- [ff89b9c](https://github.com/HafiziRuslan/RasPiAPRS/commit/ff89b9c2604e32a55bb9b566cb353621ded91155) feat(gps): enhance gps data handling and aprs message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T17:40:25+08:00*
- [44fc04c](https://github.com/HafiziRuslan/RasPiAPRS/commit/44fc04c0e27b0688025dee5edf7c9312d9b670c5) feat(main): enhance application lifecycle logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T01:02:55+08:00*
- [9575256](https://github.com/HafiziRuslan/RasPiAPRS/commit/9575256bd40be6c4a18de306caa9a1f0aa2612d7) feat(deps): add aprslib and gpsdclient dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T01:42:34+08:00*
- [278fc85](https://github.com/HafiziRuslan/RasPiAPRS/commit/278fc8504705ca3e3637bf338b9473a2ff41da98) refactor(core): migrate from configparser to dotenv for config management *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T01:31:11+08:00*
- [a56e64d](https://github.com/HafiziRuslan/RasPiAPRS/commit/a56e64d0a8a693bca616520fbcc19f5a90f3714a) feat(gps): add gpsd socket configuration and improve data handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-26T03:17:30+08:00*
- [0e27d88](https://github.com/HafiziRuslan/RasPiAPRS/commit/0e27d8868940d79d0c743f3d037df0ce1ed21c3b) feat(telegram): add telegram bot integration for notifications *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-22T00:03:00+08:00*
- [8016394](https://github.com/HafiziRuslan/RasPiAPRS/commit/8016394657b0a42635aeedbdf9b1740fdf8607d9) feat(gps): integrate modemmanager coordinates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:25:34+08:00*
- [19d7572](https://github.com/HafiziRuslan/RasPiAPRS/commit/19d7572e2ad133287c3ef38ed7e8fba991b4a58e) feat(gps): persist gpsd coordinates to config *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:12:35+08:00*
- [c30007a](https://github.com/HafiziRuslan/RasPiAPRS/commit/c30007a03c26e83b350a247d79e85b64559dd9dc) feat(gps): integrate gpsdclient for gps data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T00:20:04+08:00*
- [be55166](https://github.com/HafiziRuslan/RasPiAPRS/commit/be5516617dd0fff552d8cee5f1d1540bdc439518) feat(gps): integrate gpsd for precise location data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T23:43:30+08:00*
- [4562e7c](https://github.com/HafiziRuslan/RasPiAPRS/commit/4562e7c6661f6ef54a2d2e2f70022e43417884f1) feat(raspiaprs): add gpsd support *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T01:47:20+08:00*
- [9bbdc47](https://github.com/HafiziRuslan/RasPiAPRS/commit/9bbdc47e274e05317e6005925e0af314bb9116f1) build(ci): update gitlab sync action version to v2.1.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T15:44:28+08:00*
- [58372ed](https://github.com/HafiziRuslan/RasPiAPRS/commit/58372ed6f9972ac922b686436d1e0bc58dffd040) feat(aprs): enhance telemetry and status reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T15:02:04+08:00*
- [7079486](https://github.com/HafiziRuslan/RasPiAPRS/commit/7079486195bfe57c959716b0223f48baf2dc4def) feat(position): add altitude support to APRS position reports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T00:52:05+08:00*
- [7dcb4c5](https://github.com/HafiziRuslan/RasPiAPRS/commit/7dcb4c516aa15fe1561d269e40969b33cb4f0b1e) feat(position): enhance aprs position reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-20T02:41:58+08:00*
- [8cdeb76](https://github.com/HafiziRuslan/RasPiAPRS/commit/8cdeb76e863ac6c951d0b88e86f1b345bd40e0c0) feat(aprs): add AX.25 support to APRS *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:11:44+08:00*
- [4213fc9](https://github.com/HafiziRuslan/RasPiAPRS/commit/4213fc9bc5ed66c08535a7be04f1194e10248c66) feat(mmdvm): add POCSAG support and update telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:04:54+08:00*
- [00a10ed](https://github.com/HafiziRuslan/RasPiAPRS/commit/00a10edcb7e5e7af7548cfa7d4d357d312ca50ea) feat(mmdvm): add mmdvm mode reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:00:59+08:00*
- [848be69](https://github.com/HafiziRuslan/RasPiAPRS/commit/848be69c68588b1dca55558b30eae7dcab4dfcde) feat(uptime): include local time in uptime string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:23:58+08:00*
- [4e83e74](https://github.com/HafiziRuslan/RasPiAPRS/commit/4e83e746882640f8829c5a28123829beb420f0c8) feat(dmr): Add DMR master connection status to status output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:06:07+08:00*
- [2f1e85e](https://github.com/HafiziRuslan/RasPiAPRS/commit/2f1e85e4e6c4ec718bab6655ae0a21808b6f9ae5) feat(system): add DMRGateway status and master info *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T21:46:51+08:00*
- [9bea76d](https://github.com/HafiziRuslan/RasPiAPRS/commit/9bea76d1b202fc661c350b108b47ce3f5cd498d9) feat(main): add network traffic monitoring *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T03:11:13+08:00*
- [ce3ac1a](https://github.com/HafiziRuslan/RasPiAPRS/commit/ce3ac1aea60713fd70ef72bdeff41069f2385687) feat(config): enhance configuration management and data handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T02:22:21+08:00*
- [bf0690e](https://github.com/HafiziRuslan/RasPiAPRS/commit/bf0690e8bc6a0581e122507d6a3bef8fa5c38099) feat(main): add github link to position comment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T02:13:54+08:00*
- [c421616](https://github.com/HafiziRuslan/RasPiAPRS/commit/c4216168f8d3fd09bd14df3016a2ab19057bfbe4) feat(aprs): add modem firmware version to aprs comment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T02:00:38+08:00*
- [54b3759](https://github.com/HafiziRuslan/RasPiAPRS/commit/54b3759fcfdb109b389692814cff3fd511e88b5c) feat(readme): add disk usage metric *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T21:37:32+08:00*
- [07fb14d](https://github.com/HafiziRuslan/RasPiAPRS/commit/07fb14dbc8fdff83cbac550d3fef93c22d7a6e87) feat(telemetry): add disk usage to APRS telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T21:36:55+08:00*

### 🐛 Bug Fixes in beta4

- [ebeada7](https://github.com/HafiziRuslan/RasPiAPRS/commit/ebeada728fd9d82b42e0f8e8157b218001854a4e) fix(position): explicitly cast speed variables to float *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T21:03:08+08:00*
- [de9bad5](https://github.com/HafiziRuslan/RasPiAPRS/commit/de9bad5c9710933fa013b7574b7eb3efaec49f13) style(output): improve position report speed formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:45:19+08:00*
- [fb7bbd8](https://github.com/HafiziRuslan/RasPiAPRS/commit/fb7bbd8224edfaf0a1bd1a82ac2e2d2728e7cf58) refactor(status): streamline gps satellite status formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:22:31+08:00*
- [84b03b4](https://github.com/HafiziRuslan/RasPiAPRS/commit/84b03b40d048220bbff5c9a1c2a718830b4c13a1) fix(aprs): prevent division by zero errors *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:16:35+08:00*
- [9925e85](https://github.com/HafiziRuslan/RasPiAPRS/commit/9925e85e8706edeb7311ffb07f12afae21810080) refactor(logging): clarify aprs connection error messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T18:40:33+08:00*
- [8552841](https://github.com/HafiziRuslan/RasPiAPRS/commit/8552841f540a201b302def8af832a6c362bbb65f) fix(beaconing): ensure speed values are integers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T18:38:02+08:00*
- [41e8f52](https://github.com/HafiziRuslan/RasPiAPRS/commit/41e8f5235d1c12833900360596034197e26ebc16) fix(beaconing): use numeric speed for comparison *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T18:13:55+08:00*
- [09f78dc](https://github.com/HafiziRuslan/RasPiAPRS/commit/09f78dc4eb39aa590b8f8f1936c8dc63aedcc0c1) fix(beaconing): adjust symbols for smart beaconing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T14:51:24+08:00*
- [5ad7661](https://github.com/HafiziRuslan/RasPiAPRS/commit/5ad766178e76f8f9e90af6bc26f7fef622c229f6) fix(gps): improve satellite status reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T07:30:23+08:00*
- [f1c83b9](https://github.com/HafiziRuslan/RasPiAPRS/commit/f1c83b9ce82aecbe95a10e5a7c49d3451b1e333a) refactor(uptime): change uptime output format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T07:24:48+08:00*
- [a36d062](https://github.com/HafiziRuslan/RasPiAPRS/commit/a36d06216020fe7fcb32fbad42a390e731271a8e) fix(status): remove unnecessary formatting from status message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T03:29:15+08:00*
- [26600de](https://github.com/HafiziRuslan/RasPiAPRS/commit/26600de657d4d95bc694cc709ef5197692e5c67a) fix(telemetry): improve status text generation for location *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T03:19:56+08:00*
- [0732446](https://github.com/HafiziRuslan/RasPiAPRS/commit/0732446707cf52910c82a67eaef9193e058c4a0a) fix(aprs): improve connection retry logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T19:37:29+08:00*
- [71bd1a4](https://github.com/HafiziRuslan/RasPiAPRS/commit/71bd1a4b420669995e39dc4de5b2f207dd7ddaf3) fix(config): update relay path to include TCPIP prefix *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:46:59+08:00*
- [d114847](https://github.com/HafiziRuslan/RasPiAPRS/commit/d11484771d5d28045367fba0be50038a196de203) fix(aprs): adjust path formatting for APRS packets *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:41:18+08:00*
- [87934a7](https://github.com/HafiziRuslan/RasPiAPRS/commit/87934a72d9493c691da6ef1c33dc7aeb9ea6aa6a) fix(aprs): adjust packet formatting for path inclusion *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:36:30+08:00*
- [02251af](https://github.com/HafiziRuslan/RasPiAPRS/commit/02251affddecdc2102b9ce22cccd85dbf15489c7) refactor(config): update MMDV callsign path formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:32:39+08:00*
- [edb27d3](https://github.com/HafiziRuslan/RasPiAPRS/commit/edb27d36fcbe21653e943716ec1e2337e6f543cd) fix(dmr): improve DMR master detection logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:24:40+08:00*
- [b9ccc40](https://github.com/HafiziRuslan/RasPiAPRS/commit/b9ccc40a54123130e16e8c1f831cab9aa3a47168) fix(ais): remove unused consumer call *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T12:53:33+08:00*
- [ac84907](https://github.com/HafiziRuslan/RasPiAPRS/commit/ac84907115207ccdacabafded2e85e2b03c47f46) fix(aprslib): improve APRS connection retry logic and filter application *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T11:59:19+08:00*
- [af3b459](https://github.com/HafiziRuslan/RasPiAPRS/commit/af3b4594b1f423a4db58ebf32b55fd7fb234eb21) fix(logging): improve error reporting in APRS communication *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T23:02:01+08:00*
- [21a9cd4](https://github.com/HafiziRuslan/RasPiAPRS/commit/21a9cd40f689e2d08e8981d690be543ad2c98906) fix(osinfo): adjust kernel version string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T10:29:13+08:00*
- [1d85c17](https://github.com/HafiziRuslan/RasPiAPRS/commit/1d85c17688911166fccbae0b8e801f887b3953a4) fix(telemetry): correct sequence initialization for telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:11:40+08:00*
- [7b7afe6](https://github.com/HafiziRuslan/RasPiAPRS/commit/7b7afe6b70cf3530148882da43a395be4121fc4e) fix(telemetry): remove redundant seq argument *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:05:20+08:00*
- [c29237a](https://github.com/HafiziRuslan/RasPiAPRS/commit/c29237a59b4cd190213fd90aaf53f9470ad59474) fix(operation): enable scheduled data transmissions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:03:17+08:00*
- [7d19a39](https://github.com/HafiziRuslan/RasPiAPRS/commit/7d19a390d86222aacec3f2e985f7719e009f8e5d) fix(timer): ensure timer counter wraps correctly *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:29:06+08:00*
- [e82aa1d](https://github.com/HafiziRuslan/RasPiAPRS/commit/e82aa1d8a516cf3f4bab791c50c1cb0ca2075199) fix(logging): correct logging date format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:20:15+08:00*
- [13c7952](https://github.com/HafiziRuslan/RasPiAPRS/commit/13c7952b6ec7da53850d0f20730db9fc8fd9a652) fix(flow): introduce delay in main execution loop *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:04:47+08:00*
- [1c5271e](https://github.com/HafiziRuslan/RasPiAPRS/commit/1c5271e9e97373b7996396746fad5845d2196d1e) fix(core): prevent slow beaconing at zero speed *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:41:43+08:00*
- [2875383](https://github.com/HafiziRuslan/RasPiAPRS/commit/287538352d77cc99c905004b9994f957bb6c02e1) refactor(core): simplify function sequence handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:17:04+08:00*
- [378acdb](https://github.com/HafiziRuslan/RasPiAPRS/commit/378acdb2879808209a1150bd8b903ff6a3964668) fix(beaconing): cast smart beaconing speeds to integers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T04:35:25+08:00*
- [61fe035](https://github.com/HafiziRuslan/RasPiAPRS/commit/61fe03558fe9f490ee95bf5322cd4fb31495ea52) fix(logging): fix position label in telegram logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T03:36:05+08:00*
- [a6001b2](https://github.com/HafiziRuslan/RasPiAPRS/commit/a6001b29641ca55ef0abc46024aa2e3ceb7f3dbe) fix(aprs): fix speed and course data formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T00:04:12+08:00*
- [72fe416](https://github.com/HafiziRuslan/RasPiAPRS/commit/72fe41640bd9e3aa6462ece78910b286a66ca8b4) fix(telemetry): fix telemetry message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T23:54:26+08:00*
- [dc9e0ce](https://github.com/HafiziRuslan/RasPiAPRS/commit/dc9e0ce91864c990b5ebe9e6924941fbfa3b0316) fix(status): handle null gps timestamp with fallback *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:55:12+08:00*
- [44fcfca](https://github.com/HafiziRuslan/RasPiAPRS/commit/44fcfcae01c393969a95fdd54cc61d6c26f96eff) fix(status): use gps time for status reports *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:53:07+08:00*
- [488cd4f](https://github.com/HafiziRuslan/RasPiAPRS/commit/488cd4fa4d9b1a39ce3ab77442ded1f396c87d27) fix(status): fix incorrect variable in timestamp check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:38:49+08:00*
- [182b0cb](https://github.com/HafiziRuslan/RasPiAPRS/commit/182b0cbd9fe8e0356c313dcf62df02158385deef) fix(gps): fix speed logic for symbols *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:25:09+08:00*
- [3c80f4c](https://github.com/HafiziRuslan/RasPiAPRS/commit/3c80f4c7d0d5565d7bdd84a3513ba6625a5bf45b) fix(aprs): improve error handling and logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T06:07:44+08:00*
- [a5c9076](https://github.com/HafiziRuslan/RasPiAPRS/commit/a5c9076babe25c7e19da4806c5efc89b08570537) chore(changelog): include version in group headers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T02:46:27+08:00*
- [ca70d9b](https://github.com/HafiziRuslan/RasPiAPRS/commit/ca70d9b1daeeed6b7d28b2f11835643117d3580e) fix(main): await telemetry and status coroutines *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T02:18:28+08:00*
- [553f7cd](https://github.com/HafiziRuslan/RasPiAPRS/commit/553f7cd1347275beaad3e99467d994338a3eb0d1) fix(telemetry): update temperature unit label *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T01:38:29+08:00*
- [3255cb8](https://github.com/HafiziRuslan/RasPiAPRS/commit/3255cb843e41f80207f2fdcbd2ad0d00bd4ac43d) fix(main): remove prefix and comma from timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-23T07:23:13+08:00*
- [97208c2](https://github.com/HafiziRuslan/RasPiAPRS/commit/97208c26567649dbf4450d474e65ae269255abde) fix(cpu): correct cpu load calculation scaling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T19:03:31+08:00*
- [83ad8a9](https://github.com/HafiziRuslan/RasPiAPRS/commit/83ad8a9a6f1a6378c675aeec29782a7d7850d809) fix telegram precision error *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-21T13:06:32+08:00*
- [4f1234c](https://github.com/HafiziRuslan/RasPiAPRS/commit/4f1234c9237a0247a1bdd92f0b7848d9ff1782bd) fix telegram precision value *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-21T11:19:53+08:00*
- [98386f1](https://github.com/HafiziRuslan/RasPiAPRS/commit/98386f1ae625c857bab81953bd947214d4aa84b6) fix(aprs): only log on successful position transmission *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T00:37:07+08:00*
- [15a6e12](https://github.com/HafiziRuslan/RasPiAPRS/commit/15a6e12143f98c6cf23aa2c9f459e9e10d3d14af) refactor(reporting): optimize uptime and time calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T00:09:43+08:00*
- [6ee5e15](https://github.com/HafiziRuslan/RasPiAPRS/commit/6ee5e156864d53f93f50fc56435ab45862bc50f1) fix(system): calculate correct uptime duration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T21:56:48+08:00*
- [114c6b2](https://github.com/HafiziRuslan/RasPiAPRS/commit/114c6b235f708650a0a624ffdd70eca4b942f40f) fix(metrics): correct cpu load and temperature scaling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T21:49:27+08:00*
- [be713e5](https://github.com/HafiziRuslan/RasPiAPRS/commit/be713e53a6b4d69a98e81b005e16b4e357531bae) fix(metrics): correct memory usage calculation units *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T21:42:11+08:00*
- [6f1fbaa](https://github.com/HafiziRuslan/RasPiAPRS/commit/6f1fbaad5d80b7c013f98557477ffef0754c0eca) fix(data): ensure disk usage returns integer *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T21:38:11+08:00*
- [293abba](https://github.com/HafiziRuslan/RasPiAPRS/commit/293abba823974790cb5fdc9017fb406290b891a6) fix(system): ensure cpu load average is integer *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T21:35:40+08:00*
- [20dc1f7](https://github.com/HafiziRuslan/RasPiAPRS/commit/20dc1f718aafe6dc7f59fb6bc9a6f6c614f46de9) refactor(system): use standard library for kernel version retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T21:27:44+08:00*
- [db3119d](https://github.com/HafiziRuslan/RasPiAPRS/commit/db3119dae89a542aee6dece6127020aab7cd26fc) fix(system): correctly calculate used disk space *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T20:13:53+08:00*
- [e726629](https://github.com/HafiziRuslan/RasPiAPRS/commit/e726629281171888bbc9f998029441ca73dc2437) fix(system): wrap shell command for disk usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T19:48:15+08:00*
- [66bd197](https://github.com/HafiziRuslan/RasPiAPRS/commit/66bd197dde62c5de0bab4490b3856d15c7105799) fix(utils): strip whitespace from disk usage output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T19:33:37+08:00*
- [d09f201](https://github.com/HafiziRuslan/RasPiAPRS/commit/d09f201caa8263caa55c7d55c7276677ebf9b45a) fix(metrics): improve system metrics error logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T19:15:24+08:00*
- [b4efe6c](https://github.com/HafiziRuslan/RasPiAPRS/commit/b4efe6c1fc2af02443fa30bd04292d843ed9f836) fix(utils): correctly calculate used disk space *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T19:02:17+08:00*
- [b626401](https://github.com/HafiziRuslan/RasPiAPRS/commit/b62640181b9691eb412556491da4ab2492d1a949) fix(system): correct scaling factor for disk usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T18:40:40+08:00*
- [b7fadf9](https://github.com/HafiziRuslan/RasPiAPRS/commit/b7fadf9899e3cddd769522290190d0abb53d48f9) fix(metrics): calculate used memory correctly *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T17:58:03+08:00*
- [c55a99f](https://github.com/HafiziRuslan/RasPiAPRS/commit/c55a99fe7068b0e6d13918b3beb4bba1e7fb992e) fix(telegram): prepend callsign to telegram log messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T22:55:39+08:00*
- [9490ab9](https://github.com/HafiziRuslan/RasPiAPRS/commit/9490ab9d19a6d7efadd02f1977bd6637999c7d4f) fix(telegram): remove unnecessary reply parameters from logs_to_telegram *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T21:37:24+08:00*
- [f5e645e](https://github.com/HafiziRuslan/RasPiAPRS/commit/f5e645e26b36aa048fc63ca7a15fa4a679be44bb) fix(gpsd): handle GPSD_ENABLE environment variable *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T21:03:11+08:00*
- [0e2def9](https://github.com/HafiziRuslan/RasPiAPRS/commit/0e2def95b48afb17f4db3269f585621811a19677) test(gps): improve gpsd client usage and data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-12T00:14:08+08:00*
- [d28cad2](https://github.com/HafiziRuslan/RasPiAPRS/commit/d28cad2e1cc4aecc154efd513d58cae0f7897aec) fix(gps): ensure correct type for gps data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T18:46:52+08:00*
- [f87c552](https://github.com/HafiziRuslan/RasPiAPRS/commit/f87c552c4f0ed4659e32c598e9c6229efdec2028) test(gps): improve logging messages and fix satellite return value *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T18:43:07+08:00*
- [2bd7700](https://github.com/HafiziRuslan/RasPiAPRS/commit/2bd770017b78313cc04828e66cff17bc7ae672f1) fix: ident to tab 4 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T18:34:48+08:00*
- [59950fb](https://github.com/HafiziRuslan/RasPiAPRS/commit/59950fbb3fbc9e5fe6aedef8c90f95dd64c08aa7) fix(gps): remove accuracy from position report *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T09:06:40+08:00*
- [68e2444](https://github.com/HafiziRuslan/RasPiAPRS/commit/68e2444e3d95120f720e22532a99c463344040d9) fix(gps): remove unused nSat variable *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T08:47:37+08:00*
- [6b54e7e](https://github.com/HafiziRuslan/RasPiAPRS/commit/6b54e7e00700a728a983456146bbe5ee2493b8d1) fix(gpsd): correct gps position check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T02:57:57+08:00*
- [58ef198](https://github.com/HafiziRuslan/RasPiAPRS/commit/58ef198515c1b5661faaf10a0d2a56eb4303b796) fix(gpsd): use 'is not' for float comparison *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T02:54:04+08:00*
- [9292fbf](https://github.com/HafiziRuslan/RasPiAPRS/commit/9292fbf3b19782ff076ac9ef1b1ed370911549a3) fix(repo): correct repository URL in cliff config and main script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T00:18:06+08:00*
- [eb077c3](https://github.com/HafiziRuslan/RasPiAPRS/commit/eb077c3e37b393f06e551789bfcff83fe54247ab) refactor(main): sort import & fix identation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T23:41:06+08:00*
- [362c350](https://github.com/HafiziRuslan/RasPiAPRS/commit/362c350e83e796d1e20cb9e2ce173faa17e727a3) fix(main): reduce tab spacing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T23:28:40+08:00*
- [78333ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/78333ffc409fb72a22b1d5e72fa41989fd866634) fix(scripts): correct virtual environment activation path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T23:22:31+08:00*
- [fbe6426](https://github.com/HafiziRuslan/RasPiAPRS/commit/fbe6426b7335b3d43838e90f80800bffdc369bfa) refactor(ci): streamline release asset upload process *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:46:06+08:00*
- [3a2e694](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a2e694b07d2a33105d13f78a50c46f5a30fef29) chore(config): update cliff configuration and release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:27:19+08:00*
- [c171dcf](https://github.com/HafiziRuslan/RasPiAPRS/commit/c171dcfe9e88db704de0ca2c577ae618223893b1) fix(ci): adjust git-cliff checkout depth and file paths *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:07:01+08:00*
- [77e664b](https://github.com/HafiziRuslan/RasPiAPRS/commit/77e664be3f2fd89d3cd44cfddc6165a785023270) ci(cliff): disable conventional commits parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:02:10+08:00*
- [b038646](https://github.com/HafiziRuslan/RasPiAPRS/commit/b038646d39f38760559fb0696c8d0e351f544f93) build(ci): update file paths in release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T18:41:24+08:00*
- [5ffb75f](https://github.com/HafiziRuslan/RasPiAPRS/commit/5ffb75f034f8215195bf9128413a7d62d4b172a1) fix(telemetry): correct CPU load calculation in telegram logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T11:50:33+08:00*
- [eb3a671](https://github.com/HafiziRuslan/RasPiAPRS/commit/eb3a671ac309b5b407829a623a7ebd3f53bd76b5) fix: remove files error for the moment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:50:55+08:00*
- [06e9bb3](https://github.com/HafiziRuslan/RasPiAPRS/commit/06e9bb3b22db16a219f541247a92d0956c067a5c) fix: files error *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:49:54+08:00*
- [0032e2d](https://github.com/HafiziRuslan/RasPiAPRS/commit/0032e2dd3cb66ad9f50ee1866527575126d25a68) fix: * doesn't match any files in actions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:47:15+08:00*
- [8da74e3](https://github.com/HafiziRuslan/RasPiAPRS/commit/8da74e351387acec6409919e2358e0aa8bed3a59) fix: sync cpuload precision to 0.1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:36:03+08:00*
- [0e1a854](https://github.com/HafiziRuslan/RasPiAPRS/commit/0e1a854ed2e24eadf2a47af0ccccfc9286515bd0) fix: sync all precision to 0.1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:28:21+08:00*
- [fb926bf](https://github.com/HafiziRuslan/RasPiAPRS/commit/fb926bf8bb686f08eb53236e98d8969b489aca9f) fix: type-error *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:12:30+08:00*
- [d31d83c](https://github.com/HafiziRuslan/RasPiAPRS/commit/d31d83ceaad9fd6a2b7d68ab994798194538e7af) fix: type-error in telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T05:55:29+08:00*
- [3ccf7ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/3ccf7ff2b8762049e1282db10bdd23e3649c8603) fix(aprs): correct parameter names for memory units *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-08T21:30:22+08:00*
- [9678e72](https://github.com/HafiziRuslan/RasPiAPRS/commit/9678e721a859b3c3a523bd58c0fe54ce130e5a9b) fix(ais): move filter setting after successful connection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-07T12:37:09+08:00*
- [7554c3c](https://github.com/HafiziRuslan/RasPiAPRS/commit/7554c3c92cd7550e0f821d3d58eae7f4cccba55b) fix(aprs): ensure filter is set after connection attempt *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-07T12:32:20+08:00*
- [d35371d](https://github.com/HafiziRuslan/RasPiAPRS/commit/d35371d51471c2ba0ecc71b4b39c948b9eb931c4) fix(gps): correct gpsd position handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-05T06:30:37+08:00*
- [a50a151](https://github.com/HafiziRuslan/RasPiAPRS/commit/a50a151a4fe6716e609ccc3f62c901d1a3b7e068) fix(main): correct telemetry and status timing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T19:29:14+08:00*
- [a7d6853](https://github.com/HafiziRuslan/RasPiAPRS/commit/a7d6853854bec97454efbfa618e190108b4f9285) fix(main): fix async call in send_position *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T19:28:25+08:00*
- [2897474](https://github.com/HafiziRuslan/RasPiAPRS/commit/2897474d32e99e41e6b4de5b8ba836c73644763f) fix(main): correct telemetry and status sending logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T19:07:34+08:00*
- [d77d6d7](https://github.com/HafiziRuslan/RasPiAPRS/commit/d77d6d79bebb8bfc3033dd2ade8e9dde47231d8f) fix(dmr): correct dmr master list creation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T19:04:38+08:00*
- [cb6edcb](https://github.com/HafiziRuslan/RasPiAPRS/commit/cb6edcb6432e462b00bf18db966ec0f7775228d7) fix(main): correct telemetry sequence and logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T17:46:55+08:00*
- [e67c6d1](https://github.com/HafiziRuslan/RasPiAPRS/commit/e67c6d12ea46972bb7ff6f8c2434e34c92930f68) fix(dmr): correct dmrmaster extraction from logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T15:54:40+08:00*
- [4bf064f](https://github.com/HafiziRuslan/RasPiAPRS/commit/4bf064f0aafc5fc76d0c75d4615aac1fcb2b0767) fix(main): correct header sending frequency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T15:29:32+08:00*
- [70b0f5c](https://github.com/HafiziRuslan/RasPiAPRS/commit/70b0f5c2bffeb38aec8c4b5d304ee49d75314aaa) fix(main): correct aprs reporting loop *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T15:28:00+08:00*
- [c19c9c5](https://github.com/HafiziRuslan/RasPiAPRS/commit/c19c9c54c12b6049be9154f2ff9c5fcb1d172dd3) fix(gpsd): correct gpsd position and add satellite data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T15:07:33+08:00*
- [16814c5](https://github.com/HafiziRuslan/RasPiAPRS/commit/16814c59d1024414b6a5cac59234f4c82f459318) fix identation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T03:25:32+08:00*
- [238ef20](https://github.com/HafiziRuslan/RasPiAPRS/commit/238ef20de14356408e09f1e74a9e2e081c7a8263) fix(osinfo): correct os name parsing in get_osinfo *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:21:17+08:00*
- [7661508](https://github.com/HafiziRuslan/RasPiAPRS/commit/766150813d90df2a553f9fd405eea36f241b0595) fix(osinfo): improve os information retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:15:30+08:00*
- [ff43ce8](https://github.com/HafiziRuslan/RasPiAPRS/commit/ff43ce8294626fa87ccc98453b4b7ab41041f2d9) fix(dmr): correct master callsign retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:56:37+08:00*
- [f61bb0b](https://github.com/HafiziRuslan/RasPiAPRS/commit/f61bb0bd56e428f4564bdf093e4f1ec728edefa1) fix(telegram): correct telegram message id logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:37:56+08:00*
- [afcd413](https://github.com/HafiziRuslan/RasPiAPRS/commit/afcd4130de37d1d02119b838b99a207f5129f3d8) fix(osinfo): correct osname parsing in get_osinfo *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:30:15+08:00*
- [62dd184](https://github.com/HafiziRuslan/RasPiAPRS/commit/62dd18428aec983cac04d5319cb815392741b4cf) fix(telegram): correct link_preview_options format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:26:44+08:00*
- [57d3ea6](https://github.com/HafiziRuslan/RasPiAPRS/commit/57d3ea6b8f35583f9784d0ae87706e4fc885a6b9) fix(telegram): fix telegram location sending logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:25:21+08:00*
- [a44a609](https://github.com/HafiziRuslan/RasPiAPRS/commit/a44a60987b773c107146ec071e1dcfbdfdebaadb) fix(position): correct coordinate conversion in send_position *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T18:20:06+08:00*
- [8fdd294](https://github.com/HafiziRuslan/RasPiAPRS/commit/8fdd294e8e016cbded9b0ebe80f9fde5443eacf0) fix(position): correct lat/lon to integer for aprs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T18:15:16+08:00*
- [258a4e4](https://github.com/HafiziRuslan/RasPiAPRS/commit/258a4e4e4277625026de47edcc6262491091570f) fix(telegram): improve telegram message logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T18:08:44+08:00*
- [9b4cd78](https://github.com/HafiziRuslan/RasPiAPRS/commit/9b4cd780bcffe07c29571d41c6fd001f02644c0b) fix(gps): handle gpsd errors and fallback to env vars *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T17:58:32+08:00*
- [6ebaa41](https://github.com/HafiziRuslan/RasPiAPRS/commit/6ebaa4103c9850030ed432bfa368ecd8322f5392) fix(gps): ensure gpsd coordinates are set before return *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T17:54:41+08:00*
- [132dbd6](https://github.com/HafiziRuslan/RasPiAPRS/commit/132dbd6b7e377dd94d20ff0a321bfaee5850d19e) fix(gps): increase gpsdclient timeout *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T17:49:08+08:00*
- [4d79f68](https://github.com/HafiziRuslan/RasPiAPRS/commit/4d79f6884b1d75624e65ed6bd1d137253b8438ec) fix(main): correct ais header sending frequency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T15:54:53+08:00*
- [a400895](https://github.com/HafiziRuslan/RasPiAPRS/commit/a40089530e17ac02436b1ed7170c84dec2d940a7) fix(telemetry): correct cpu temp decimal places *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T00:55:31+08:00*
- [ac68302](https://github.com/HafiziRuslan/RasPiAPRS/commit/ac683029f5c63b749183a2fd9f827d0091d44703) fix(telemetry): improve telegram logs format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T00:51:35+08:00*
- [721e3d9](https://github.com/HafiziRuslan/RasPiAPRS/commit/721e3d941401254f19b5cbae1ef43c82f6b81762) fix(telemetry): fix telemetry sending without await *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T00:40:10+08:00*
- [fd248be](https://github.com/HafiziRuslan/RasPiAPRS/commit/fd248be40c070623359a5cef33b8d57943191e43) fix(main): correct async call for send_position *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:42:27+08:00*
- [850a290](https://github.com/HafiziRuslan/RasPiAPRS/commit/850a290356b517bccd1a80f8e7767d571d5907de) fix(telegram): correct telegram token env variable name *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:40:02+08:00*
- [36bd2a3](https://github.com/HafiziRuslan/RasPiAPRS/commit/36bd2a3230bddb512849ac479d2af81352632555) fix(gps): correct .env quoting for gps coordinates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:13:22+08:00*
- [03e2f1f](https://github.com/HafiziRuslan/RasPiAPRS/commit/03e2f1f9f923f981e0d64c1ad65ad458370277dd) fix(position): correct lat/lon conversion in send_position *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:06:42+08:00*
- [70f11dd](https://github.com/HafiziRuslan/RasPiAPRS/commit/70f11dd1e0b341b1168ff4129d41d19f581acae0) fix(gps): correct return type for get_gpsd_coordinate *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:05:07+08:00*
- [740c6ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/740c6ff91de79a65746eb25e7f12d31e921a8baf) fix(position): correct lat/lon to integer *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:01:30+08:00*
- [ed9e2d9](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed9e2d9f6d2a7f9dbed14b2ff9aa749f1c2286b8) fix(config): correct data type for aprs coordinates *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T21:56:32+08:00*
- [26d2d72](https://github.com/HafiziRuslan/RasPiAPRS/commit/26d2d725110749ba0a607e093f682a73f9ab0111) fix(gpsd): correct gpsd coordinate retrieval and handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T21:48:16+08:00*
- [ab27a85](https://github.com/HafiziRuslan/RasPiAPRS/commit/ab27a85094151e4a17a5a83d4eb93166aa283228) fix(gpsd): improve gpsd coordinate retrieval logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T21:42:55+08:00*
- [0067e5d](https://github.com/HafiziRuslan/RasPiAPRS/commit/0067e5db771c171e041c1c3cd5052f5e9340abb3) fix(gps): ensure valid gpsd data before processing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T21:32:54+08:00*
- [e36e154](https://github.com/HafiziRuslan/RasPiAPRS/commit/e36e15480bc9a387ba497203a57150c44294f3ae) fix(cli): exit gracefully on keyboard interrupt *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T14:57:04+08:00*
- [15841c3](https://github.com/HafiziRuslan/RasPiAPRS/commit/15841c369637c6ba6dc0f093583f06111cfec2c2) fix(gps): handle gpsd coordinate retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T14:54:52+08:00*
- [243205a](https://github.com/HafiziRuslan/RasPiAPRS/commit/243205a42d71ae252d57f816ec71631698b50fb5) fix(deps): update gpsdclient import *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T14:48:38+08:00*
- [5bbf948](https://github.com/HafiziRuslan/RasPiAPRS/commit/5bbf94816372cbace65b07fd7bd7543e8589d3b0) fix(gps): correct latitude and longitude type in gpsd *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:35:38+08:00*
- [c64b31b](https://github.com/HafiziRuslan/RasPiAPRS/commit/c64b31b4c57465528e2fde53a13384c25829f5fc) fix(gps): increase GPSDClient timeout *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:28:23+08:00*
- [8f547a6](https://github.com/HafiziRuslan/RasPiAPRS/commit/8f547a6808792db48a102d77d407b4f5cafc4ac7) fix(main): correct log and sequence file paths *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:18:49+08:00*
- [fd9006b](https://github.com/HafiziRuslan/RasPiAPRS/commit/fd9006b2587935c2676e713d01caac8eedf1cd77) fix(config): correct logging call in config class *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:15:43+08:00*
- [4607c79](https://github.com/HafiziRuslan/RasPiAPRS/commit/4607c79183445e6dcabb30236669c734318ba7cf) fix(logging): correct log file path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:14:41+08:00*
- [14d0b89](https://github.com/HafiziRuslan/RasPiAPRS/commit/14d0b894d585648bbec4ead5608481e7baabdb24) fix(gps): correct conditional statement in coordinate validation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:06:43+08:00*
- [8d8c391](https://github.com/HafiziRuslan/RasPiAPRS/commit/8d8c39170492e3cbecc5d631767527ba02b2fc14) fix(gps): handle gpsd no fix scenario *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:02:11+08:00*
- [1451518](https://github.com/HafiziRuslan/RasPiAPRS/commit/145151848e4fefc8871ed1c7f1503acded7aada5) fix(config): correct logging configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T03:49:55+08:00*
- [30ad5ed](https://github.com/HafiziRuslan/RasPiAPRS/commit/30ad5edc044e909ddacf4000c7174ee6f7f909b5) fix(modemmanager): handle missing return *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-26T03:20:42+08:00*
- [bf705fe](https://github.com/HafiziRuslan/RasPiAPRS/commit/bf705fe024e41614bed5af207b0d1d7116e69a47) fix(gps): fix coordinate return on exception *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-26T03:18:12+08:00*
- [4e6f959](https://github.com/HafiziRuslan/RasPiAPRS/commit/4e6f9595cf621d999f54fa2c7e8c55ca9fe6a5c4) fix(mmcli): correct modem index usage in location retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T22:51:27+08:00*
- [437fe08](https://github.com/HafiziRuslan/RasPiAPRS/commit/437fe08887e3136da99646f5b89600e71e40e7a5) fix(aprs): correct modemmanager coordinates and aprs position *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T22:38:31+08:00*
- [b205ac5](https://github.com/HafiziRuslan/RasPiAPRS/commit/b205ac56266becb1481ffa45624868baf0ccbd75) fix(gps): correct return statement indentation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:38:58+08:00*
- [b3e81f6](https://github.com/HafiziRuslan/RasPiAPRS/commit/b3e81f6f4e4fa6fef9f66f1194a6f29db7f140d8) fix(gps): fix gpsd coordinate return *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:36:52+08:00*
- [396eb8f](https://github.com/HafiziRuslan/RasPiAPRS/commit/396eb8f18a2de4d371c587d510d5594f0045e1a7) fix(gps): correct coordinate handling when GPSD data is invalid *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:30:59+08:00*
- [b1e3744](https://github.com/HafiziRuslan/RasPiAPRS/commit/b1e3744a01af2cc1adbf476cf46512bcb513115f) fix(gps): fix return statement in get_gpsd_coordinate function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:22:46+08:00*
- [41e0db9](https://github.com/HafiziRuslan/RasPiAPRS/commit/41e0db971fe461d8d7d4e8fd04a2213b475501ce) fix(gps): fix config write when gpsd data is valid *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:15:53+08:00*
- [93bef5f](https://github.com/HafiziRuslan/RasPiAPRS/commit/93bef5f625458d565ebb6547e5c196632ea71eb0) fix(gps): correct typo in gpsd coordinate retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-21T21:13:35+08:00*
- [946123f](https://github.com/HafiziRuslan/RasPiAPRS/commit/946123f432cbec190a3cdc8adb2d6a1d148565b1) refactor(gps): improve gps data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:50:44+08:00*
- [794efc7](https://github.com/HafiziRuslan/RasPiAPRS/commit/794efc7c629bd993a718ae52a4e7a25174d99594) fix(gps): correct return statement placement *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:46:17+08:00*
- [1e4c6aa](https://github.com/HafiziRuslan/RasPiAPRS/commit/1e4c6aa0c2528708f308ddce80102324a5c8206a) fix(gps): correct mmcli execution path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:41:15+08:00*
- [6b25c26](https://github.com/HafiziRuslan/RasPiAPRS/commit/6b25c268186e3181ff12db992dddebab91e60a26) fix(gps): correct gps data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:39:29+08:00*
- [877ed01](https://github.com/HafiziRuslan/RasPiAPRS/commit/877ed015608cb8d3f779154bd4c820495c007e91) fix(gps): correct script execution path in gps data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:36:17+08:00*
- [4693185](https://github.com/HafiziRuslan/RasPiAPRS/commit/46931859630f0145d0b86cd9ac470c545dc0f46f) fix(gps): correct mmcli execution path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:32:48+08:00*
- [014c0a5](https://github.com/HafiziRuslan/RasPiAPRS/commit/014c0a59994c10815d62a94dbabe588dfbc7c1ac) fix(gps): correct gps data retrieval script execution *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:29:30+08:00*
- [7a7daef](https://github.com/HafiziRuslan/RasPiAPRS/commit/7a7daef91f68fc2edcd142f834f09dbbba8ce756) fix(gps): correct path for mmcli_loc_get.sh execution *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:27:46+08:00*
- [9575e68](https://github.com/HafiziRuslan/RasPiAPRS/commit/9575e68e0f34b9f5b210778b1eef939ba8209798) fix(logging): enable timed rotating file handler for logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:17:04+08:00*
- [82af820](https://github.com/HafiziRuslan/RasPiAPRS/commit/82af82043c872af8635a102c9927e98a0452c4bf) fix(logging): disable log rotation to resolve file permission issue *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:14:24+08:00*
- [7b63777](https://github.com/HafiziRuslan/RasPiAPRS/commit/7b637775719f1381720150775619a7e7ca3bbb1a) fix(gps): improve gps data logging format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:05:55+08:00*
- [e76feb5](https://github.com/HafiziRuslan/RasPiAPRS/commit/e76feb54ec730e2e24f79c4de5633798f5b61a59) fix(main.sh): add virtual environment setup and dependency installation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-19T16:20:48+08:00*
- [ec381c1](https://github.com/HafiziRuslan/RasPiAPRS/commit/ec381c103262d8aafa5349e37d5630ad2bc72211) fix(gpsd): add enable option to GPSD configuration and adjust sleep timing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-12T22:47:28+08:00*
- [2ad1002](https://github.com/HafiziRuslan/RasPiAPRS/commit/2ad10021b89ef1c2847e703102260cf149a15cf7) revert [9da0215](https://github.com/HafiziRuslan/raspiaprs/commit/9da02157025d350bb65a93f5dc9bb23fc1a2bb4b) *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T04:16:59+08:00*
- [52b43bf](https://github.com/HafiziRuslan/RasPiAPRS/commit/52b43bfd65327b245086b920279cf0caa610eeef) fix(config): simplify GPSD enable check in configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T03:28:31+08:00*
- [c6f005d](https://github.com/HafiziRuslan/RasPiAPRS/commit/c6f005dae7477241db0669d2146697642f816fb4) fix(gpsd): add enable option to GPSD configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T03:16:11+08:00*
- [37abf9d](https://github.com/HafiziRuslan/RasPiAPRS/commit/37abf9d05276edd9dfd10562b4f25b64d97983dd) fix(config): update gps device path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T02:14:41+08:00*
- [f764ebb](https://github.com/HafiziRuslan/RasPiAPRS/commit/f764ebbdc46285f3823183c9c01e781be6334aef) fix(raspiaprs): remove unused gpsd device option *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T02:12:47+08:00*
- [0e28848](https://github.com/HafiziRuslan/RasPiAPRS/commit/0e28848d35b2af988b124f913304e57c2ea923d4) fix: correct telemetry data order *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-10T16:37:51+08:00*
- [736db5d](https://github.com/HafiziRuslan/RasPiAPRS/commit/736db5d0610b6355cbad6c96ac92ecc6ac35ad8a) fix(raspiaprs): correct telemetry format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-10T16:34:40+08:00*
- [01d6fe1](https://github.com/HafiziRuslan/RasPiAPRS/commit/01d6fe19ceeaf11a9fad791fef901df6b8192f1c) fix(telemetry): correct time format in telemetry string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T16:09:27+08:00*
- [4d0e0bb](https://github.com/HafiziRuslan/RasPiAPRS/commit/4d0e0bbba0a8fc386998930927cd8ad8d3684455) fix(aprs): correct uptime format for aprs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T16:03:33+08:00*
- [cbd641a](https://github.com/HafiziRuslan/RasPiAPRS/commit/cbd641a67b49398e069ca003bf4b7f95203273a6) fix(telemetry): improve uptime formatting and connection stability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T16:01:10+08:00*
- [5c9b6f5](https://github.com/HafiziRuslan/RasPiAPRS/commit/5c9b6f54c16ae3a0e583eed166e695ec100526b9) fix(telemetry): correct status message format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T15:51:08+08:00*
- [16f43c6](https://github.com/HafiziRuslan/RasPiAPRS/commit/16f43c65004b493f5645b8b51b2cc91977aec858) fix(position): correct aprs position format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-20T02:56:25+08:00*
- [ba8d673](https://github.com/HafiziRuslan/RasPiAPRS/commit/ba8d6730af5a95be4a2ed4f1350cfd21973949b4) fix(position): correct altitude formatting in APRS payload *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-20T02:54:54+08:00*
- [788f8fa](https://github.com/HafiziRuslan/RasPiAPRS/commit/788f8fa8be9a4d51d3eca019577a0e8fa6720acf) fix(position): correct altitude formatting in APRS payload *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-20T02:50:45+08:00*
- [3189757](https://github.com/HafiziRuslan/RasPiAPRS/commit/31897578ea977adc9beb6942343cb2172131ec14) fix(position): correct aprs packet format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-20T02:45:56+08:00*
- [f233bf6](https://github.com/HafiziRuslan/RasPiAPRS/commit/f233bf6485a9ac9723c8b483e60df12a32cdf447) fix(aprs): correct string formatting in aprs script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-16T00:32:36+08:00*
- [be1013b](https://github.com/HafiziRuslan/RasPiAPRS/commit/be1013b92a463e3784bc533a57babc7904f1d8f4) fix(dmr): correct XLX master identification *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-23T23:32:07+08:00*
- [3995222](https://github.com/HafiziRuslan/RasPiAPRS/commit/399522219c3f06e41045575259b03ee839a2e099) fix(raspiaprs): remove redundant pass statements *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-11T21:48:44+08:00*
- [bde2864](https://github.com/HafiziRuslan/RasPiAPRS/commit/bde28643f035a68c27fe7827d54bff388383b848) fix(dmr): correct dmrmaster count check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-11T21:28:27+08:00*
- [117c175](https://github.com/HafiziRuslan/RasPiAPRS/commit/117c175107e587e8fe0235e993468212501356d8) fix(dmr): correct dmr master string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-11T21:24:26+08:00*
- [dee531f](https://github.com/HafiziRuslan/RasPiAPRS/commit/dee531f7901ba3b828b6dd3a127c53fa8e01b5de) fix(raspiaprs): update radio mode names and telemetry format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T22:44:01+08:00*
- [633bcea](https://github.com/HafiziRuslan/RasPiAPRS/commit/633bcea741895db493396cac7dc98201f77fa7e0) fix(raspiaprs): correct telemetry format for modes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:37:07+08:00*
- [65a9c91](https://github.com/HafiziRuslan/RasPiAPRS/commit/65a9c91d38dddc5d5a72d99f398d2aa499cda545) fix(config): use fallback for configparser get *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:33:10+08:00*
- [d304981](https://github.com/HafiziRuslan/RasPiAPRS/commit/d3049819abd3b5e5d12416d4a8aa40a74431884d) fix(raspiaprs): correct parameter names in header *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:29:34+08:00*
- [5959a51](https://github.com/HafiziRuslan/RasPiAPRS/commit/5959a51ff4b26c3fcf048c0a72317c478600f276) fix(config): simplify MMDVM mode detection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:28:38+08:00*
- [b1cab10](https://github.com/HafiziRuslan/RasPiAPRS/commit/b1cab1012a5d495b753d5f5e8f966ed3c44f1194) fix(raspiaprs): remove AX.25 from MMDVM mode check and telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:22:33+08:00*
- [57bb3be](https://github.com/HafiziRuslan/RasPiAPRS/commit/57bb3bed3f2535fabc79b8f69287f6062012aa24) fix(systemd): ensure network is online before starting service *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:16:16+08:00*
- [5949a7f](https://github.com/HafiziRuslan/RasPiAPRS/commit/5949a7f39d20888713e9e4aba02f9ecdfe0eb4b6) fix(systemd): ensure network is available before starting service *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T10:09:56+08:00*
- [6512325](https://github.com/HafiziRuslan/RasPiAPRS/commit/65123256b4b12fdb2cea243c16b812a4bd1bbe80) docs(README): simplify systemctl commands *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T04:30:23+08:00*
- [a655fed](https://github.com/HafiziRuslan/RasPiAPRS/commit/a655fedb3718d260aefa46578ae55caf980bbfd4) fix(logging): improve reflector log parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T20:23:38+08:00*
- [1b43555](https://github.com/HafiziRuslan/RasPiAPRS/commit/1b435557b8a61869b022e5f4338f5caad36372be) fix(systemd): adjust service restart limits *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T19:58:28+08:00*
- [ae7efb5](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae7efb57fc803a59272d742c83c815304816e3ff) fix(dmr): improve dmr master connection string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T05:08:22+08:00*
- [14ef30a](https://github.com/HafiziRuslan/RasPiAPRS/commit/14ef30a74a37bf09b948f2a3191c5408a6aa0f4e) fix(raspiaprs): Correctly parse DMR master and reflector information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T05:05:36+08:00*
- [b7559d9](https://github.com/HafiziRuslan/RasPiAPRS/commit/b7559d9ee63a43763cfe9d3cad91539df1a52ddb) fix(raspiaprs): correct dmr master connection string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:58:01+08:00*
- [0d3432f](https://github.com/HafiziRuslan/RasPiAPRS/commit/0d3432f07cb0e5d0c01c712977d3aa475297fcef) fix(raspiaprs): correct DMR master log parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:55:00+08:00*
- [e69997c](https://github.com/HafiziRuslan/RasPiAPRS/commit/e69997c91125dbac0ab41e8749e8cd00366e3222) fix(raspiaprs): correct regex for XLX identification *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:50:51+08:00*
- [871a8a8](https://github.com/HafiziRuslan/RasPiAPRS/commit/871a8a8a1bccb3dfe8cc837f770531eef3279a00) fix(raspiaprs): remove unused DMR master DC log parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:39:38+08:00*
- [b67abb2](https://github.com/HafiziRuslan/RasPiAPRS/commit/b67abb2364e6cae64a83168b7fc92a0d8f411f50) fix(raspiaprs): correct DMR master parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:35:49+08:00*
- [c7a2815](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7a2815eaaffa2036ae807eb89132ab3daa4fae0) fix(raspiaprs): Correctly handle DMR master data processing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:32:49+08:00*
- [36e8ae7](https://github.com/HafiziRuslan/RasPiAPRS/commit/36e8ae7f925cfd1c4ad12bd5fade9e924569adea) fix(uptime): remove timezone specifier from uptime string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:26:12+08:00*
- [61dd8d4](https://github.com/HafiziRuslan/RasPiAPRS/commit/61dd8d4eacd9ac7a7f025bbd0e224c3c236aa3b7) fix(vnstat): correct parsing of vnstat output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:19:43+08:00*
- [7015b46](https://github.com/HafiziRuslan/RasPiAPRS/commit/7015b46e61f7b0b7a70594d2138dc2a8d13b7557) fix(raspiaprs): correct DMR master connection string and position comment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:13:38+08:00*
- [3024776](https://github.com/HafiziRuslan/RasPiAPRS/commit/3024776596e033545d7407f293572e47963cf304) fix(raspiaprs): improve DMR master connection logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:09:10+08:00*
- [d28fa86](https://github.com/HafiziRuslan/RasPiAPRS/commit/d28fa862b454127f7aeff8c4f535602d02bedb1a) fix(dmr): correct config parsing for dmrgw *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:07:43+08:00*
- [9f7cd86](https://github.com/HafiziRuslan/RasPiAPRS/commit/9f7cd863f28c5384df199426105cd1389951447e) fix(dmr): correctly handle DMR master string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:04:13+08:00*
- [49dde87](https://github.com/HafiziRuslan/RasPiAPRS/commit/49dde87d5723a06944a1f0755b2232995c78793c) fix(raspiaprs): correct XLX DC identification in dmrmaster *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T03:57:42+08:00*
- [3718759](https://github.com/HafiziRuslan/RasPiAPRS/commit/3718759b60d01cedad793a39c256eed08ebd3762) fix(dmr): ensure cc is empty when dmr is disabled *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T03:55:29+08:00*
- [ec1396f](https://github.com/HafiziRuslan/RasPiAPRS/commit/ec1396ff6cd3915e4b7e5c963e0dea1d99eb194b) fix(dmr): improve dmrgw master detection and handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T03:50:13+08:00*
- [69e5611](https://github.com/HafiziRuslan/RasPiAPRS/commit/69e56111848a9d2e52c87a68b431431634d06314) fix(traffic): improve network traffic reporting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T02:45:20+08:00*
- [898610d](https://github.com/HafiziRuslan/RasPiAPRS/commit/898610db88962baf0bf9fec01205396518b23882) fix(raspiaprs): sort dmrmasters correctly *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T23:36:05+08:00*
- [2d4ce61](https://github.com/HafiziRuslan/RasPiAPRS/commit/2d4ce619b80b4ba46b590d3dab0411b5bd050db4) fix(raspiaprs): improve DMR master display *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T23:33:41+08:00*
- [8be5239](https://github.com/HafiziRuslan/RasPiAPRS/commit/8be5239c87e0e68d5f020a65352712a7875e463b) fix(raspiaprs): correctly parse DMR master logs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T23:29:50+08:00*
- [364046a](https://github.com/HafiziRuslan/RasPiAPRS/commit/364046ab172b0bd6c018f6131ff53e35c4b9e17f) fix(raspiaprs): correctly assign software version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T22:25:32+08:00*
- [6cb84ef](https://github.com/HafiziRuslan/RasPiAPRS/commit/6cb84ef772b7ef47b81b2b84defba5557b5d31df) fix(raspiaprs): improve DMR master parsing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T22:17:41+08:00*
- [2bfcd5b](https://github.com/HafiziRuslan/RasPiAPRS/commit/2bfcd5b3a74896f40118e07b16738f295c1dcdf9) fix(raspiaprs): resolve dmrmaster data duplication *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T22:11:27+08:00*
- [d071b30](https://github.com/HafiziRuslan/RasPiAPRS/commit/d071b305e6bebc0cc91a6f9dd56c5e2edbf07886) fix(dmr): correct dmrmaster parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T22:08:01+08:00*
- [114e24b](https://github.com/HafiziRuslan/RasPiAPRS/commit/114e24b7ed6390d03686879042105aa3f20ec286) fix(raspiaprs): correctly parse DMR master calls *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T22:03:31+08:00*
- [baf2a52](https://github.com/HafiziRuslan/RasPiAPRS/commit/baf2a525506766cebdd58bf41574bf6c5784050d) fix(raspiaprs): correct master parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T21:53:53+08:00*
- [8cbbf45](https://github.com/HafiziRuslan/RasPiAPRS/commit/8cbbf4532acf3e7fb8e52570b48ef85138fcca55) fix(raspiaprs): correct DMRS master connection string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T21:48:59+08:00*
- [5352b7b](https://github.com/HafiziRuslan/RasPiAPRS/commit/5352b7b3d2047b7ca5f01188902caba28def283c) fix(service): adjust service restart and startup behavior *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-02T21:24:40+08:00*
- [dc29e8d](https://github.com/HafiziRuslan/RasPiAPRS/commit/dc29e8de0d6e03c9b29482be8eab0d7fafe8bf24) fix(osinfo): correct Pi-Star/WPSD version string format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T17:42:44+08:00*
- [e2a3830](https://github.com/HafiziRuslan/RasPiAPRS/commit/e2a3830dd14b2aa5d2ad333608b0bc8d2a34fd32) fix(osinfo): correct os info formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T15:50:31+08:00*
- [4b051ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/4b051ffca13d63adeefb7b519769c50a8f4448e7) fix(config): resolve passcode retrieval from config file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T15:42:46+08:00*
- [ae6fe7b](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae6fe7b4dc65677106fac0a58219b68c50b77483) fix(telemetry): correct formatting of aprs comment field *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T15:37:49+08:00*
- [9d468b7](https://github.com/HafiziRuslan/RasPiAPRS/commit/9d468b7f4015cf32a3411fd209ed508315f24e11) fix(telemetry): correct data type for traffic value *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T03:26:44+08:00*
- [8c6779f](https://github.com/HafiziRuslan/RasPiAPRS/commit/8c6779f993383908318ac93f28fe775febb24e62) fix(config): correct passcode retrieval from config file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T03:24:52+08:00*
- [713be3d](https://github.com/HafiziRuslan/RasPiAPRS/commit/713be3dd2ca2e93ced34e3ef92706e6a4fd021e1) fix(traffic): correct index for traffic statistics *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T03:21:32+08:00*
- [fd00f4d](https://github.com/HafiziRuslan/RasPiAPRS/commit/fd00f4ded097da2bb0eeebddfdb574a78c8c047b) fix(traffic): correct traffic data type and add logging for sleep *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T03:19:39+08:00*
- [3bef005](https://github.com/HafiziRuslan/RasPiAPRS/commit/3bef005cef43a8ebe6eca0cca3c16af32244bd84) fix(aprs): correct uptime format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T02:14:25+08:00*
- [fda5998](https://github.com/HafiziRuslan/RasPiAPRS/commit/fda599888a13c334fa20ad3b9a44748a17f5492b) fix(general): correct uptime format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T02:04:37+08:00*
- [d7375d7](https://github.com/HafiziRuslan/RasPiAPRS/commit/d7375d784f88c4d54dad551ab22f0b74076422e5) fix(telemetry): correct uptime string format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T02:02:52+08:00*
- [4b41163](https://github.com/HafiziRuslan/RasPiAPRS/commit/4b41163ba3bff149d2dd6c1d6d0ed9c7893c3a71) fix(aprs): correct uptime format and add timestamp *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T01:36:55+08:00*
- [4b559d7](https://github.com/HafiziRuslan/RasPiAPRS/commit/4b559d7ba78d4ed197b434b4dd1f7bdc253c65e0) fix(aprs): correct EQNS format in send_header *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T21:40:44+08:00*
- [95cc697](https://github.com/HafiziRuslan/RasPiAPRS/commit/95cc697508fce44e00e71b24cf33f81da735b383) fix(ax.25): correct aprs header equations *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T21:40:18+08:00*
- [8bbd56d](https://github.com/HafiziRuslan/RasPiAPRS/commit/8bbd56de5bdfe6b2358a893472b6a8fc3d96f92e) fix(telemetry): correct callsign format in telemetry string *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T20:31:07+08:00*
- [6e2f67c](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e2f67c111aa1c7f31b97cf14c13345870ef4ecb) fix(telemetry): correct format string in send_header and main *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T20:29:54+08:00*
- [2623147](https://github.com/HafiziRuslan/RasPiAPRS/commit/2623147895e435909f48f4179fe79d034e44d0a1) fix(telemetry): correct callsign formatting in aprs messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T20:28:48+08:00*
- [b0e707c](https://github.com/HafiziRuslan/RasPiAPRS/commit/b0e707cc8ca7f405cff591660ecdc692fbb8489a) fix(telemetry): correct string formatting in telemetry and uptime messages *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T20:23:24+08:00*
- [c7a359c](https://github.com/HafiziRuslan/RasPiAPRS/commit/c7a359ccc185731ed521d6637e427a69fb3620f1) fix(main): correct uptime string and randomize sleep *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T20:21:47+08:00*
- [e2e1462](https://github.com/HafiziRuslan/RasPiAPRS/commit/e2e14625fc622c9253805565c8c8b209c93a7750) fix(aprs): improve uptime format for readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T05:45:44+08:00*
- [fe3b5b9](https://github.com/HafiziRuslan/RasPiAPRS/commit/fe3b5b91249b3417884c4efcbb25e44c093ec160) Fix get_uptime function: move current time retrieval above uptime calculation for accurate display *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T00:28:04+08:00*
- [74a26b0](https://github.com/HafiziRuslan/RasPiAPRS/commit/74a26b01f252dfa92020ea8d3dadc842a9c82171) Fix send_header function: update parameter names for consistency in data transmission *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T17:09:44+08:00*
- [4e62299](https://github.com/HafiziRuslan/RasPiAPRS/commit/4e62299cfd312dd75fa6d3634811f61364b62217) Fix get_modem function: replace subprocess.run with check_output for improved output handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T17:06:42+08:00*
- [977ad32](https://github.com/HafiziRuslan/RasPiAPRS/commit/977ad3244a830b4da33180c50c9ba77971d5cc52) Fix get_modem function: update subprocess.run to capture stdout for better error handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T17:04:40+08:00*
- [bdf2cac](https://github.com/HafiziRuslan/RasPiAPRS/commit/bdf2cac264b49ff1842c1fd982e203859cb1a847) Fix get_modem function: update datetime usage for log file naming and replace check_output with run for better error handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T14:27:57+08:00*
- [20e8a7b](https://github.com/HafiziRuslan/RasPiAPRS/commit/20e8a7b07a8394f289df5841308326e7165c2efb) Fix get_freemem function: ensure return value is an integer for accurate free memory percentage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-22T02:12:01+08:00*
- [3f1c944](https://github.com/HafiziRuslan/RasPiAPRS/commit/3f1c944655333ad30fa1be6b617510c023afa2d6) Fix get_load function: ensure return value is an integer for accurate load percentage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-22T02:10:00+08:00*
- [aa7799c](https://github.com/HafiziRuslan/RasPiAPRS/commit/aa7799c13e1f2d4b66e259e40c2cf96f11831335) Fix formatting in rpiaprs.conf: adjust spacing for password and filter comments *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-22T01:50:29+08:00*
- [c8cbe17](https://github.com/HafiziRuslan/RasPiAPRS/commit/c8cbe176ac768d0eb8257a611c3612fc27c7ce71) Fix get_freemem function: adjust memory calculation for more precise free memory percentage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-21T23:32:45+08:00*
- [63166a2](https://github.com/HafiziRuslan/RasPiAPRS/commit/63166a2c13068a8ca2371012813120aac86e3377) Fix get_freemem function: correct memory calculation by adjusting cache memory division *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-21T23:23:18+08:00*
- [01a6d2e](https://github.com/HafiziRuslan/RasPiAPRS/commit/01a6d2e57e7d21f6de751a1c8849707cae4d454d) Fix get_load function: convert core count to float for accurate CPU load calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-21T23:19:48+08:00*
- [5621a2b](https://github.com/HafiziRuslan/RasPiAPRS/commit/5621a2ba8e092a3018311522ce8104fe674b0635) Update get_osinfo function: fix kernel and OS version retrieval logic for accurate output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:16:58+08:00*
- [c60070d](https://github.com/HafiziRuslan/RasPiAPRS/commit/c60070d377f96720fa1ca68da018b8c465b410c9) Fix send_header function: update EQNS parameter for improved precision *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T13:59:42+08:00*
- [a235329](https://github.com/HafiziRuslan/RasPiAPRS/commit/a2353296d951f841a0cf1c77df35691754fff95d) Fix formatting issue in default configuration: separate 'sleep' value from 'pip' *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T05:55:25+08:00*
- [2d2c250](https://github.com/HafiziRuslan/RasPiAPRS/commit/2d2c25030bc87582e2c5642d478374b3a43c735f) Fix logging message and adjust indentation in get_uptime function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T05:45:09+08:00*
- [f624040](https://github.com/HafiziRuslan/RasPiAPRS/commit/f624040d774311b4c972cab33219693f35002d9b) fix connection error *by [@0x9900](https://github.com/0x9900) on 2021-04-02T01:31:58+08:00*

### 💼 Other in beta4

- [0a2c74c](https://github.com/HafiziRuslan/RasPiAPRS/commit/0a2c74c5c25cbff348469cfeb9e5b62f74cd9af8) debug telemetry *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:55:21+08:00*
- [38c3fb0](https://github.com/HafiziRuslan/RasPiAPRS/commit/38c3fb078df63dec6d241bdad4bbf676a5dec24f) debug sleep *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:46:45+08:00*
- [431d32e](https://github.com/HafiziRuslan/RasPiAPRS/commit/431d32e67299beee03869531b63456053fa93772) another timer debug *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:37:55+08:00*
- [76547ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/76547ff246668f71a6e5f40ad306ffa8dba45c24) debug tmr *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:34:45+08:00*
- [b6af481](https://github.com/HafiziRuslan/RasPiAPRS/commit/b6af4813eecb7bda782695aa44bf18ad27f97830) debug value of tmr%cfg.sleep *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:31:56+08:00*
- [7ca5fea](https://github.com/HafiziRuslan/RasPiAPRS/commit/7ca5feab8dadcc31d36ca8a00001e106c445d290) Make script executable *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T03:38:27+08:00*
- [baaca4d](https://github.com/HafiziRuslan/RasPiAPRS/commit/baaca4daea8ec51adb2f4fd173d18d34f8699ac6) run changelog on push *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:54:38+08:00*
- [519de53](https://github.com/HafiziRuslan/RasPiAPRS/commit/519de532f31462fbe0373d2c060fe80a585d2e45) Update Python versions in pylint workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T03:29:29+08:00*
- [adcdb56](https://github.com/HafiziRuslan/RasPiAPRS/commit/adcdb56936f31652a715b22b3cec7810aa269497) Set package-ecosystem to 'pip' in dependabot config *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:55:55+08:00*
- [19c5d22](https://github.com/HafiziRuslan/RasPiAPRS/commit/19c5d22c87a202a1bc7834f5feb5c93e7d282b0c) Delete .github/workflows/pylint.yml *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:50:38+08:00*
- [3b53229](https://github.com/HafiziRuslan/RasPiAPRS/commit/3b53229f7b7bec39129b6678934a371c5211e4d8) Add Pylint workflow for Python code analysis *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:38:53+08:00*
- [4cbc175](https://github.com/HafiziRuslan/RasPiAPRS/commit/4cbc175b872d0826a497706ba948b924fc988a72) Add GitHub Actions workflow to sync with GitLab *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-21T15:40:39+08:00*
- [4a9c89d](https://github.com/HafiziRuslan/RasPiAPRS/commit/4a9c89da076a76836b331971770be9a2eb967553) Add source reference to README: include link to aprstar repository *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T17:30:20+08:00*
- [3e7345d](https://github.com/HafiziRuslan/RasPiAPRS/commit/3e7345d3203a9c765bb617b96f00c1f64a204810) Add new LICENSE file: include BSD 2-Clause License with updated copyright information *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T17:21:32+08:00*
- [454f65c](https://github.com/HafiziRuslan/RasPiAPRS/commit/454f65cf6d95497c8f6f62a7689c43849c28a36d) Remove ExecStartPre directive for 90-second delay in raspiaprs.service *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T16:56:43+08:00*
- [efc56ff](https://github.com/HafiziRuslan/RasPiAPRS/commit/efc56ffddbeb7e315d56d116be54b502f7f8a61a) Update raspiaprs.service: increase RestartSec to 15 and add ExecStartPre for a 90-second delay *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T16:52:42+08:00*
- [d5eb411](https://github.com/HafiziRuslan/RasPiAPRS/commit/d5eb41148b5b437fb4f3b9e33b6ad39c7be896a3) Update SSID configuration: change default SSID from 1 to 10 in raspiaprs.conf and from 1 to 0 in raspiaprs.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-25T23:25:49+08:00*
- [f6ad6ae](https://github.com/HafiziRuslan/RasPiAPRS/commit/f6ad6aefdeda4e4229b5ebb489a54736ff51d63d) Update configuration files: standardize call sign format and improve comments in raspiaprs.conf and raspiaprs.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-25T23:23:57+08:00*
- [3f5ae3f](https://github.com/HafiziRuslan/RasPiAPRS/commit/3f5ae3f98b70f8056eb0af54789a8feea61120c4) Refactor project structure: rename files and update configuration for consistency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-22T13:48:48+08:00*
- [c593e4e](https://github.com/HafiziRuslan/RasPiAPRS/commit/c593e4e0ffc79312d2599fc96f06507e4b75caac) Update README.md: enhance clarity and formatting in installation and usage instructions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-22T01:45:41+08:00*
- [cea3944](https://github.com/HafiziRuslan/RasPiAPRS/commit/cea394494a89e4dc73b44feaba0f707001f03e7a) Refactor memory and load calculations: improve accuracy in get_load and get_freemem functions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-22T01:36:52+08:00*
- [ea08158](https://github.com/HafiziRuslan/RasPiAPRS/commit/ea081582761b212475ac9d0fef02201cee94c3d7) Update load and memory functions: improve CPU load calculation and refine memory usage metrics *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-21T23:18:19+08:00*
- [0608e84](https://github.com/HafiziRuslan/RasPiAPRS/commit/0608e843f90523fac94a905a0c1ea3f158194ed4) Update get_osinfo function: adjust OS version formatting for improved readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:39:48+08:00*
- [913ef4f](https://github.com/HafiziRuslan/RasPiAPRS/commit/913ef4fdc71e57d2133a037a022723cca0fd74b4) Update README.md: add update instructions for RPi-APRS service *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:31:19+08:00*
- [e0fc005](https://github.com/HafiziRuslan/RasPiAPRS/commit/e0fc0051ad1162c0e81cdb2412255b27bf7a5c44) Update main function: change telemetry data structure from dictionary to string format for improved clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:29:45+08:00*
- [e626a6e](https://github.com/HafiziRuslan/RasPiAPRS/commit/e626a6ebd01ace5b3e64675ca38486646e7845ee) Refactor main function: replace data structure with individual sends for telemetry and uptime, improve logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:29:21+08:00*
- [930677f](https://github.com/HafiziRuslan/RasPiAPRS/commit/930677f88894a7243a11ab035f1aa376b99bf091) Update main function: change data structure from list to dictionary for improved clarity and logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:25:26+08:00*
- [24f8cf9](https://github.com/HafiziRuslan/RasPiAPRS/commit/24f8cf952e133ea701933000737cfd0ca7c87959) Update get_osinfo function: refine kernel and OS version retrieval logic for improved accuracy *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:20:32+08:00*
- [8d84b11](https://github.com/HafiziRuslan/RasPiAPRS/commit/8d84b11db418eb0b3caf3ac634999884baaf7ae8) Update get_osinfo function: enhance kernel and OS version retrieval, improve error handling for PiStar and WPSD release files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T15:09:51+08:00*
- [814577c](https://github.com/HafiziRuslan/RasPiAPRS/commit/814577c6def3ffad63969e0d94936adb7ddbb5bd) Update get_osinfo function: improve kernel version retrieval and handle exceptions for PiStar and WPSD release files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:58:13+08:00*
- [9e30722](https://github.com/HafiziRuslan/RasPiAPRS/commit/9e30722ffe39b57a6d335270b4662369e5ec8964) Update rpiaprs.py: correct variable names for PiStar and WPSD release files and enhance version retrieval logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:54:38+08:00*
- [9554dcb](https://github.com/HafiziRuslan/RasPiAPRS/commit/9554dcb8c37c54145f478a0ef93a6fd07d5118df) Refactor Config class: update server and port properties for clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:40:41+08:00*
- [b43740a](https://github.com/HafiziRuslan/RasPiAPRS/commit/b43740a90774681a73fc1d6237cf3405fae5b765) Update README.md: improve installation commands formatting and add troubleshooting tips *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:39:56+08:00*
- [05a5937](https://github.com/HafiziRuslan/RasPiAPRS/commit/05a5937e8b559a3d6df8d20f42d9283ce8910ffd) Update README.md and rpiaprs.conf: improve clarity of installation instructions and configuration comments *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:33:03+08:00*
- [03a53e1](https://github.com/HafiziRuslan/RasPiAPRS/commit/03a53e159a0913948f1e9c6ae0a533d65ddc1036) Update rpiaprs.conf: enhance comments for latitude, longitude, and altitude fields to improve clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:22:22+08:00*
- [9335ead](https://github.com/HafiziRuslan/RasPiAPRS/commit/9335ead56777c126f6124ab7f2b976a86c35d6c0) Update README.md: streamline installation instructions by consolidating commands *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:16:34+08:00*
- [36a21eb](https://github.com/HafiziRuslan/RasPiAPRS/commit/36a21eb17c07ec51e111affca30c8c0bbab2b32a) Update README.md: improve installation instructions and clarify configuration steps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:13:54+08:00*
- [1ad6d39](https://github.com/HafiziRuslan/RasPiAPRS/commit/1ad6d3958ddc7bca7428236562d64d7523f118ef) Refactor memory and uptime reporting: simplify freemem return value, update piversion formatting, and enhance position packet comment structure *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-19T19:41:00+08:00*
- [3243b0a](https://github.com/HafiziRuslan/RasPiAPRS/commit/3243b0a25c67530a6692cc06c1a9810d0911652e) Update packet comment format: change GitHub link to use HTTPS for improved security *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-15T00:42:55+08:00*
- [3bc9bae](https://github.com/HafiziRuslan/RasPiAPRS/commit/3bc9baedbe05e2cfcdfcc6e9aa1bdc7bcd99bc92) Update APRS-IS configuration: change password placeholder and modify filter setting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T21:04:52+08:00*
- [165a481](https://github.com/HafiziRuslan/RasPiAPRS/commit/165a4818781ae28e71b29b404df63c4576b9e061) Reorder packet comment format: move GitHub link to the front for better visibility *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T20:55:52+08:00*
- [fe663de](https://github.com/HafiziRuslan/RasPiAPRS/commit/fe663de9081ab60370519299874d26d87eba8c1a) Improve DMR frequency shift display: add conditional formatting for TX/RX frequency differences *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T20:51:32+08:00*
- [72256a4](https://github.com/HafiziRuslan/RasPiAPRS/commit/72256a496e9a59910b25edca319088e47fbdad34) Update send_header call frequency: change condition to every 10th sequence *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T20:38:43+08:00*
- [64a1ef9](https://github.com/HafiziRuslan/RasPiAPRS/commit/64a1ef94443f8aff82116666bda3a5f94ad19d37) Update README.md formatting and enhance rpiaprs.py comments: improve readability and add GitHub link *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T12:49:40+08:00*
- [69c7ddc](https://github.com/HafiziRuslan/RasPiAPRS/commit/69c7ddc7fb2a235f9b9d639058c68ff09226cf31) Refactor configuration settings and improve logging: update default values and enhance error handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T12:39:27+08:00*
- [6a912b1](https://github.com/HafiziRuslan/RasPiAPRS/commit/6a912b1bc30a915cf59a963d480fcf84ea1fc228) Update rpiaprs.service: remove Type=simple line for service configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T12:37:01+08:00*
- [40bcf51](https://github.com/HafiziRuslan/RasPiAPRS/commit/40bcf516e7632419ffb012bb7122049c75907e3e) Update .gitignore to include aprstar-WIP.py file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T12:24:09+08:00*
- [c6a706b](https://github.com/HafiziRuslan/RasPiAPRS/commit/c6a706b45bbcad59cbfb41572cc9015bf82c1259) Update installation instructions and configuration files: streamline pip install command and correct default call sign *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T05:55:06+08:00*
- [6bda08e](https://github.com/HafiziRuslan/RasPiAPRS/commit/6bda08eae9e974f3843dfec679de9f34472c7e92) Update send_position function: change tocall from "APP720" to "APP642" *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T05:46:47+08:00*
- [5923696](https://github.com/HafiziRuslan/RasPiAPRS/commit/59236968d7988e3175c1ff8f461311abdaca09ff) Update send_position function: change tocall from "APRS" to "APP720" *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T05:42:31+08:00*
- [c19c957](https://github.com/HafiziRuslan/RasPiAPRS/commit/c19c957a22505209de76befba2efb1767f2f0d19) Refactor aprstar.py: streamline imports, enhance logging, and improve configuration handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T03:31:23+08:00*
- [657bdf6](https://github.com/HafiziRuslan/RasPiAPRS/commit/657bdf6629bfcbfa0f083be9f6287f1f40326d87) Refactor project structure: rename and update files for RPi-APRS, add configuration and service files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T03:24:06+08:00*
- [328c107](https://github.com/HafiziRuslan/RasPiAPRS/commit/328c1070fea50ffddc9361a47d50806ad3a29f71) Python 3 *by [@0x9900](https://github.com/0x9900) on 2021-05-31T23:57:48+08:00*
- [19c48bb](https://github.com/HafiziRuslan/RasPiAPRS/commit/19c48bbf1d437e733ebfaacd84dcc8621fddcc83) Hardening ais connections *by [@0x9900](https://github.com/0x9900) on 2020-06-14T10:33:58+08:00*
- [99b2fa6](https://github.com/HafiziRuslan/RasPiAPRS/commit/99b2fa6775b57581e5f9a4a6357cf368139a1235) Let's make it less verbose *by [@0x9900](https://github.com/0x9900) on 2020-06-03T02:05:54+08:00*
- [a6d1bb9](https://github.com/HafiziRuslan/RasPiAPRS/commit/a6d1bb903c2a5140f4ad18a81d7a0b61ce28a3d7) Logging when the position is infered *by [@0x9900](https://github.com/0x9900) on 2020-06-03T02:01:24+08:00*
- [9b2efe3](https://github.com/HafiziRuslan/RasPiAPRS/commit/9b2efe3fb368d265763d9e5df3539681d8ca6a3d) Create LICENSE *by [@0x9900](https://github.com/0x9900) on 2020-05-31T00:16:39+08:00*
- [c372325](https://github.com/HafiziRuslan/RasPiAPRS/commit/c372325808a9b57a1e4269334144601fc97565e8) Casting the symbol into a string *by [@0x9900](https://github.com/0x9900) on 2020-05-24T01:15:31+08:00*
- [6b16425](https://github.com/HafiziRuslan/RasPiAPRS/commit/6b16425ce9934e40ce9dd0886f146833933634ea) Example of telemetry *by [@0x9900](https://github.com/0x9900) on 2020-05-19T01:13:32+08:00*
- [0984100](https://github.com/HafiziRuslan/RasPiAPRS/commit/0984100a765fb9fc1e7d39f0dbe55981452b9578) Installation notes for pi-star *by [@0x9900](https://github.com/0x9900) on 2020-05-18T10:23:26+08:00*
- [854847c](https://github.com/HafiziRuslan/RasPiAPRS/commit/854847cbd8297690e840befd98c08a8d460a58cf) readme... *by [@0x9900](https://github.com/0x9900) on 2020-05-17T23:21:10+08:00*
- [829cc3d](https://github.com/HafiziRuslan/RasPiAPRS/commit/829cc3dcc61e2f04dc854a1102b5419e30e54d4d) Adding the origin of aprstar *by [@0x9900](https://github.com/0x9900) on 2020-05-17T23:12:51+08:00*
- [6cf248f](https://github.com/HafiziRuslan/RasPiAPRS/commit/6cf248f8c6c71ba9101b8102c5226fbf0c85ffcb) How to install aprstar *by [@0x9900](https://github.com/0x9900) on 2020-05-17T23:05:16+08:00*
- [f7dc27c](https://github.com/HafiziRuslan/RasPiAPRS/commit/f7dc27c8d611f2cdd0c938afd6a51d787c376ccd) Making the code work on python 2 and 3 *by [@0x9900](https://github.com/0x9900) on 2020-05-16T00:39:32+08:00*
- [5b70ff4](https://github.com/HafiziRuslan/RasPiAPRS/commit/5b70ff4fa089dcd1fabb2fe4560489e703e3b5aa) Adding a readme file *by [@0x9900](https://github.com/0x9900) on 2020-05-15T09:45:38+08:00*
- [73b7739](https://github.com/HafiziRuslan/RasPiAPRS/commit/73b7739faa9c7811d911b8bf5477b91ef602e201) Send the header first when the program starts *by [@0x9900](https://github.com/0x9900) on 2020-05-15T09:40:19+08:00*
- [d356232](https://github.com/HafiziRuslan/RasPiAPRS/commit/d356232e4bc6477b628d3af5ee993dae7fd91861) Adding FreeMemory metric *by [@0x9900](https://github.com/0x9900) on 2020-05-15T08:13:18+08:00*
- [4de42c9](https://github.com/HafiziRuslan/RasPiAPRS/commit/4de42c9871d686e6e5c3a936b1c1acc2b81bfbaf) Initial version *by [@0x9900](https://github.com/0x9900) on 2020-05-15T04:56:39+08:00*

### 🚜 Refactor in beta4

- [8efc3d9](https://github.com/HafiziRuslan/RasPiAPRS/commit/8efc3d9f508c1a4850c7280e411c8f7000a650c6) refactor(timing): adjust beacon rate calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T00:35:04+08:00*
- [88d108f](https://github.com/HafiziRuslan/RasPiAPRS/commit/88d108f4011774bf5dec2b91776c5e54077b7039) refactor(utils): rename commented coordinate function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:30:24+08:00*
- [3ad21d6](https://github.com/HafiziRuslan/RasPiAPRS/commit/3ad21d683c4757db9e930b33e184346fe8d9e8e4) refactor(aprs): simplify gpsd environment check *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:25:53+08:00*
- [187cce3](https://github.com/HafiziRuslan/RasPiAPRS/commit/187cce317f34e54b9385831ab3c05c415793368f) refactor(gps): cleanup unused time variables *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T18:16:45+08:00*
- [dfc7156](https://github.com/HafiziRuslan/RasPiAPRS/commit/dfc7156c91c2476ceb3ab9a726873a671e8d7ceb) refactor(main): clean up unused imports and logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T16:57:17+08:00*
- [ba2083a](https://github.com/HafiziRuslan/RasPiAPRS/commit/ba2083a52a79c988d495bda16ecd75d3e7dc74cf) refactor(main): clean up imports and update string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T05:35:25+08:00*
- [f608d5a](https://github.com/HafiziRuslan/RasPiAPRS/commit/f608d5a59da49283e811648ad80841936777f8a1) refactor(status): simplify status message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T03:28:06+08:00*
- [ff085a0](https://github.com/HafiziRuslan/RasPiAPRS/commit/ff085a02004aaae2208fb2e326f402929dfe4cd1) refactor(status): adjust status message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T03:24:38+08:00*
- [f7cfdeb](https://github.com/HafiziRuslan/RasPiAPRS/commit/f7cfdeb2ea6561aec07cf023008d5fd7948d94d8) refactor(location): rename function for address retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-29T02:58:13+08:00*
- [936ec2c](https://github.com/HafiziRuslan/RasPiAPRS/commit/936ec2c3862e8344f7fc806da840b4bdfd302940) refactor(status): simplify status string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T15:42:04+08:00*
- [7a0ff7d](https://github.com/HafiziRuslan/RasPiAPRS/commit/7a0ff7d4c9a6a9eaa6790b6786e7a1c616225b5c) refactor(config): update MMDVM path construction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T15:01:26+08:00*
- [a8674e3](https://github.com/HafiziRuslan/RasPiAPRS/commit/a8674e3a39a781b646221ea45c10249726f43999) refactor(config): update MMDVMDaemon path construction *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:58:12+08:00*
- [075acfe](https://github.com/HafiziRuslan/RasPiAPRS/commit/075acfe9c897890039835ecf33d6ec0a71002150) refactor(main): remove DMR gateway logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:27:13+08:00*
- [670e3d6](https://github.com/HafiziRuslan/RasPiAPRS/commit/670e3d67148d3dfabaaef4c59e22e220e2d3626b) refactor(logging): enhance log format and suppress noisy libraries *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:09:14+08:00*
- [1a7f7d4](https://github.com/HafiziRuslan/RasPiAPRS/commit/1a7f7d4ad4341e32dee7aad63c7b62b955b16c9d) refactor(logging): adjust log format to include function name *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T13:10:00+08:00*
- [2b1702c](https://github.com/HafiziRuslan/RasPiAPRS/commit/2b1702ca0d3e1f3ecb53971dd888f38615a0bb1c) refactor(logging): enhance logging format and suppress noisy libraries *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T12:33:45+08:00*
- [f622919](https://github.com/HafiziRuslan/RasPiAPRS/commit/f6229197fa4972e8fc3dd7b06c9f9e778ba374c1) refactor(telemetry): reorder logging and telegram calls *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T10:32:20+08:00*
- [ee23ae0](https://github.com/HafiziRuslan/RasPiAPRS/commit/ee23ae00c2347eb21fa1bef5011d6ea6fe05597f) refactor(aprs): improve CSE boundary handling and initialization *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T10:24:43+08:00*
- [900a5de](https://github.com/HafiziRuslan/RasPiAPRS/commit/900a5de3598787c5464b321a1daddccbfb0b775b) refactor(logging): enable warning level for common libraries *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T09:12:51+08:00*
- [106f4da](https://github.com/HafiziRuslan/RasPiAPRS/commit/106f4da20f99424be2bbdf402c6068d29d08c826) refactor(telemetry): use proper method for sequence number *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:17:32+08:00*
- [11ccc13](https://github.com/HafiziRuslan/RasPiAPRS/commit/11ccc134da348f1e244c080633bc0410befef4bd) refactor(scheduling): adjust main loop timing and logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:58:46+08:00*
- [047c932](https://github.com/HafiziRuslan/RasPiAPRS/commit/047c9328c321f568c5a9017d431f5cfc6bda5627) refactor(aprs): make send_header synchronous *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:49:57+08:00*
- [b23e228](https://github.com/HafiziRuslan/RasPiAPRS/commit/b23e2282bafe631ba7c92f2f47b1cf2eac17e8d3) refactor(scheduling): improve transmission initialization and timing *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:34:43+08:00*
- [ca76f93](https://github.com/HafiziRuslan/RasPiAPRS/commit/ca76f930225438bf611d39f76f6c9562a8264705) refactor(main): remove unused random import *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T04:15:38+08:00*
- [901fd31](https://github.com/HafiziRuslan/RasPiAPRS/commit/901fd31be38d3c9d4a9e570ed40c010cf5c6d288) refactor(status): simplify timestamp and gps logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:51:35+08:00*
- [bfa9150](https://github.com/HafiziRuslan/RasPiAPRS/commit/bfa91509c02987b2237e45d2515d6a17daf4289a) refactor(main): simplify sleep interval logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T18:01:47+08:00*
- [ca12e3d](https://github.com/HafiziRuslan/RasPiAPRS/commit/ca12e3dbe8b3f43e4e9228dedf635c7b0a6ac5c8) refactor(main): simplify telemetry and status message logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T17:14:31+08:00*
- [6c4eb0e](https://github.com/HafiziRuslan/RasPiAPRS/commit/6c4eb0e05779360848ceeb75c5d23bcdde0a4595) refactor(status): optimize status update logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T16:26:10+08:00*
- [3829071](https://github.com/HafiziRuslan/RasPiAPRS/commit/38290710b6a8e18f073969efeda13d87c2dcbbcc) refactor(gps): include timestamp in satellite data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T13:53:26+08:00*
- [85847c8](https://github.com/HafiziRuslan/RasPiAPRS/commit/85847c8979822735855fb1c1c3d5e9376afe272b) refactor(main): simplify sleep calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T18:16:07+08:00*
- [4d19301](https://github.com/HafiziRuslan/RasPiAPRS/commit/4d19301859d5578d538fd7635cdf52f84a01aa3e) refactor(telemetry): narrow scope of try-except blocks *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T01:42:31+08:00*
- [34ef9eb](https://github.com/HafiziRuslan/RasPiAPRS/commit/34ef9eb04a55bcda8357869413c80fcc75d30775) refactor(telemetry): extract reporting functions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T01:37:58+08:00*
- [5a45092](https://github.com/HafiziRuslan/RasPiAPRS/commit/5a450928eb2a75622ecc02c6cec17dfa7d1cc6fc) refactor(telemetry): adjust cpu temperature scaling and precision *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T00:22:17+08:00*
- [75239aa](https://github.com/HafiziRuslan/RasPiAPRS/commit/75239aadc61235cc6488e080facfb0a99cbde3ec) refactor(telemetry): increase precision of system metrics *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-21T02:32:04+08:00*
- [b089121](https://github.com/HafiziRuslan/RasPiAPRS/commit/b089121a648731aea5144e8b006be725a7f03c44) refactor(gps): rename gpsd utility functions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T18:41:08+08:00*
- [464c5bf](https://github.com/HafiziRuslan/RasPiAPRS/commit/464c5bf2a672b32fc78a6d20fa64c753d65a05b8) refactor(metrics): migrate system status checks to psutil *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T20:55:20+08:00*
- [ab17168](https://github.com/HafiziRuslan/RasPiAPRS/commit/ab1716852e851c9e9003364895a7eaf51fa20585) refactor(metrics): restructure disk usage command *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T20:05:34+08:00*
- [40bc0a1](https://github.com/HafiziRuslan/RasPiAPRS/commit/40bc0a1dd287d3ad86cc8106a47414e98b442fb8) refactor(system): improve disk usage metric retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T19:28:04+08:00*
- [1fc798e](https://github.com/HafiziRuslan/RasPiAPRS/commit/1fc798e112f4d1c26259df22dc29784003fb1735) refactor(system_info): simplify memory usage calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T22:53:14+08:00*
- [40c2260](https://github.com/HafiziRuslan/RasPiAPRS/commit/40c22606b4f1d7cc32e48d1ec12ae7c8fb4a8364) refactor(main): simplify and improve code readability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-15T23:48:54+08:00*
- [b5531b0](https://github.com/HafiziRuslan/RasPiAPRS/commit/b5531b0a25f671b2ecae3506201c04086ae52e6e) docs(cliff config): update changelog template and commit parsers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T21:44:39+08:00*
- [356dcc8](https://github.com/HafiziRuslan/RasPiAPRS/commit/356dcc889707c1b9f8f0065b6ae356abde2f44f3) refactor(system): clean up type conversions in system metric functions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T05:37:11+08:00*
- [d5775f3](https://github.com/HafiziRuslan/RasPiAPRS/commit/d5775f3ba577adec43b77b3868bf58e0c46cd22a) refactor(config): improve readability and adhere to Python conventions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T00:46:01+08:00*
- [e1b7600](https://github.com/HafiziRuslan/RasPiAPRS/commit/e1b7600c2b69e271bc6bda8735fcc1a30120e60c) refactor(main): simplify header sending logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T19:24:45+08:00*
- [379e938](https://github.com/HafiziRuslan/RasPiAPRS/commit/379e9380e180742655a2a25a8ca4d03ba2d1d4d7) refactor(dmr): improve dmr master retrieval logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T18:57:11+08:00*
- [95ef291](https://github.com/HafiziRuslan/RasPiAPRS/commit/95ef29144bd1b60efbd241907f7d4c96aa909055) refactor(main): change send_header to async *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T16:09:03+08:00*
- [fb7c43b](https://github.com/HafiziRuslan/RasPiAPRS/commit/fb7c43b9da5956fc8a94cd85abb90390724dbada) refactor(location): remove modemmanager coordinates function *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T03:38:32+08:00*
- [065dad5](https://github.com/HafiziRuslan/RasPiAPRS/commit/065dad532b7a12c9e97f046c35c985e590b330d9) refactor(deps): move urllib import *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:47:51+08:00*
- [5dfb1be](https://github.com/HafiziRuslan/RasPiAPRS/commit/5dfb1be18f38831130010e8c389d142acbbf5626) refactor(main): consolidate imports and update dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T02:44:53+08:00*
- [5a16621](https://github.com/HafiziRuslan/RasPiAPRS/commit/5a166218f5d7a90e9e5170e783db4f6945de2a4d) refactor(main): convert send_header to async *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T23:35:01+08:00*
- [63bf076](https://github.com/HafiziRuslan/RasPiAPRS/commit/63bf0760ee7267f3928bb6a1c5090bfa45741cdd) refactor(main): migrate Telegram logging to asynchronous *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T22:29:14+08:00*
- [d739a6b](https://github.com/HafiziRuslan/RasPiAPRS/commit/d739a6b7eb8c6333c3421d5de1954b6fabc30f51) refactor(gps): improve gps coordinate handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:13:02+08:00*
- [84d7ba5](https://github.com/HafiziRuslan/RasPiAPRS/commit/84d7ba54e8f87631a311167473994ca690fb385d) refactor(aprs): disable telegram integration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-22T19:47:47+08:00*
- [017f98e](https://github.com/HafiziRuslan/RasPiAPRS/commit/017f98e17b089af20fb4d9ace9447ad60bbab52e) refactor(main): adjust transmission intervals for efficiency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-22T03:35:54+08:00*
- [7e90dfd](https://github.com/HafiziRuslan/RasPiAPRS/commit/7e90dfd5f5b30a7188583c97b6ed3927101d874e) refactor(gps): switch to modemmanager for gps data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T13:24:03+08:00*
- [311ca77](https://github.com/HafiziRuslan/RasPiAPRS/commit/311ca775b7a02bd03704a6d962ad42cc6f5d01fc) refactor(readme): improve documentation clarity and update file paths *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-17T22:37:03+08:00*
- [9da0215](https://github.com/HafiziRuslan/RasPiAPRS/commit/9da02157025d350bb65a93f5dc9bb23fc1a2bb4b) refactor: improve raspiaprs configuration and usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T03:55:28+08:00*
- [4c95cbb](https://github.com/HafiziRuslan/RasPiAPRS/commit/4c95cbbeedf9ad333bd20f0f96819823b1a3e44f) refactor: remove unused import *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T02:58:01+08:00*
- [7eef68d](https://github.com/HafiziRuslan/RasPiAPRS/commit/7eef68d547cafc72b8913825c1e7d4ee48c66a8b) refactor(raspiaprs): remove unused mode function and telemetry data *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-10T16:36:18+08:00*
- [95612ad](https://github.com/HafiziRuslan/RasPiAPRS/commit/95612ad8c897b21abd703fbedc06f1f241841614) refactor: remove modem firmware retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-10T16:31:23+08:00*
- [c6f658a](https://github.com/HafiziRuslan/RasPiAPRS/commit/c6f658accdf561b5168654db075fbc3a67a550a2) refactor(main): improve code readability and maintainability *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-16T00:31:09+08:00*
- [105b11c](https://github.com/HafiziRuslan/RasPiAPRS/commit/105b11c20992f0cad200044daa8d2f6c75e425d2) refactor(sequence): simplify sequence file name *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-12T02:58:26+08:00*
- [989e28f](https://github.com/HafiziRuslan/RasPiAPRS/commit/989e28f7bc2c806d9fe953d8a6866134ef3c2f62) Enhance uptime display: prepend current time to uptime string format *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-27T00:19:12+08:00*
- [bbfe141](https://github.com/HafiziRuslan/RasPiAPRS/commit/bbfe14198d132d74dbda7e9ed24d4e3972780925) Update README and refactor functions: clarify metrics terminology and rename functions for CPU load and memory usage *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-26T14:20:15+08:00*
- [1aa0ad3](https://github.com/HafiziRuslan/RasPiAPRS/commit/1aa0ad3e2d49de9d978aaf27c2523db0ce2852fe) Enhance modem firmware detection: update get_modem function to include additional modem descriptions and improve parsing logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-16T00:51:46+08:00*
- [8d9e854](https://github.com/HafiziRuslan/RasPiAPRS/commit/8d9e854bc8afe5d060dff1a20f85c389133e58a7) Enhance modem information retrieval: update get_modem function and modify packet comment to include modem details *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-15T04:43:09+08:00*
- [540fb36](https://github.com/HafiziRuslan/RasPiAPRS/commit/540fb3684de4067d09a6f3e0ad96cca631de7afb) Enhance rpiaprs configuration: add altitude parameter and improve comments for clarity *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T13:58:22+08:00*

### 📚 Documentation in beta4

- [6a328e9](https://github.com/HafiziRuslan/RasPiAPRS/commit/6a328e924336d3ee3449dee4f6769f331ce8caa5) docs(symbols): add comprehensive reference for aprs symbols *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T14:48:52+08:00*
- [7f21c5d](https://github.com/HafiziRuslan/RasPiAPRS/commit/7f21c5df4d7672bfe4a8ca8c9b1ab18930c2c877) docs(aprs): add aprs symbol specification *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T14:24:47+08:00*
- [5131739](https://github.com/HafiziRuslan/RasPiAPRS/commit/5131739904cf2a5218eb727d782504cae81fad43) docs(config): clarify aprs sleep variable description *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:35:47+08:00*
- [40b2529](https://github.com/HafiziRuslan/RasPiAPRS/commit/40b2529c8fc977993a32e0135e96b77ed9ebeef5) docs(APRS): add foundational specification documents *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T04:41:52+08:00*
- [6e88c90](https://github.com/HafiziRuslan/RasPiAPRS/commit/6e88c906d9c23f18a5346b2c2db85358d9335044) docs(aprs): remove redundant packet comment *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T01:08:41+08:00*
- [9e5130f](https://github.com/HafiziRuslan/RasPiAPRS/commit/9e5130fd0eae91926684fccab2eb061c9be9f6ea) docs(misc): add aprs protocol specification *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T13:34:32+08:00*
- [f099d35](https://github.com/HafiziRuslan/RasPiAPRS/commit/f099d3594cb9cc30121b396e4a286d640f34d1f5) docs(license): add bsd-3-clause *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T10:16:24+08:00*
- [fc6c4e6](https://github.com/HafiziRuslan/RasPiAPRS/commit/fc6c4e60c471942919583b25bc2dea3ba7420d4a) docs(cliff.toml): skip commits from github actions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T20:50:30+08:00*
- [57367b5](https://github.com/HafiziRuslan/RasPiAPRS/commit/57367b58aee0642183f3c5c5efc5a3ae77924bee) docs(changelog): update changelog generation workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T20:23:56+08:00*
- [48070b5](https://github.com/HafiziRuslan/RasPiAPRS/commit/48070b5289188927ecca55d287ad1bb957415ad2) docs(pyproject): update readme filename *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T23:22:22+08:00*
- [818dcc4](https://github.com/HafiziRuslan/RasPiAPRS/commit/818dcc414dc0cf208da1cd8c9e9ee9dbca415681) docs(changelog): update release note *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T20:45:13+08:00*
- [9fa4afe](https://github.com/HafiziRuslan/RasPiAPRS/commit/9fa4afe32c798feb269825e6e7655c5a52d0383b) docs(ci): standardize changelog file reference *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:53:43+08:00*
- [5ea4745](https://github.com/HafiziRuslan/RasPiAPRS/commit/5ea47450a31a91103b0ef325622c7907060d5a82) docs(changelog): adjust cliff configuration and release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T18:37:51+08:00*
- [387dd3a](https://github.com/HafiziRuslan/RasPiAPRS/commit/387dd3ac2ede51a951a4ba2b6d85192b61962f39) docs: update CHANGELOG.md *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:28:39+08:00*
- [12a32a5](https://github.com/HafiziRuslan/RasPiAPRS/commit/12a32a58041a913976d90c0cbc27755aff3bff4a) ci(workflows): streamline release and changelog generation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:57:31+08:00*
- [5ba959c](https://github.com/HafiziRuslan/RasPiAPRS/commit/5ba959c1cebca0d9ca5ba214bcdc91ea41527f21) docs(readme): rename README to README.md *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T01:47:15+08:00*
- [1abc4e9](https://github.com/HafiziRuslan/RasPiAPRS/commit/1abc4e9a187daed4b2f3953de8954802e523fbac) docs(readme): update license file reference *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T01:34:32+08:00*
- [9f3271b](https://github.com/HafiziRuslan/RasPiAPRS/commit/9f3271b99263839f089e17e97fda3926ef352441) docs(readme): update instructions for RasPiAPRS *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:19:21+08:00*
- [110103b](https://github.com/HafiziRuslan/RasPiAPRS/commit/110103bcef4e04caff570f633632c9869463fc54) docs(README): improve installation and configuration instructions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:07:31+08:00*
- [687af59](https://github.com/HafiziRuslan/RasPiAPRS/commit/687af590361a8f6644d9bf9caa52a2190055f23e) docs(readme): update dependencies in readme *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-22T00:06:43+08:00*
- [99bfde0](https://github.com/HafiziRuslan/RasPiAPRS/commit/99bfde0c2e330a3eb66ef2c077562778c944f713) docs(README): add gpsd to dependency list *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:56:47+08:00*
- [75cae4c](https://github.com/HafiziRuslan/RasPiAPRS/commit/75cae4c62bcfed1bda1b49474c70ed2770df14b2) docs(gitignore): add log folder to gitignore *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:15:19+08:00*
- [a6c59aa](https://github.com/HafiziRuslan/RasPiAPRS/commit/a6c59aa8a5334adb79ae5a3e437ed28410255ac3) docs(config): update GPSD configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-11T01:50:33+08:00*
- [816f404](https://github.com/HafiziRuslan/RasPiAPRS/commit/816f404594fe7f7e6830f59a510d5b14fcc9683f) docs(readme): remove unused metrics *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-10T16:20:04+08:00*
- [bdacf6f](https://github.com/HafiziRuslan/RasPiAPRS/commit/bdacf6fb9d54d368ca18594e8c9f8b55400419f7) docs(main): add docstrings to functions and classes *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-10-16T00:59:15+08:00*
- [b140219](https://github.com/HafiziRuslan/RasPiAPRS/commit/b140219fb5add32e2fe4afe9e01be9936da17aab) docs(README): update traffic metric description *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-19T02:21:11+08:00*
- [906b02a](https://github.com/HafiziRuslan/RasPiAPRS/commit/906b02a81d2dc0d7af4a28c7e911fb7206683d20) docs(readme): update installation path for raspiaprs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T21:29:08+08:00*
- [a279e8d](https://github.com/HafiziRuslan/RasPiAPRS/commit/a279e8de17de33b2922631fbece64052362dddde) docs(readme): correct service disable command order *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T23:01:29+08:00*
- [50f6b7e](https://github.com/HafiziRuslan/RasPiAPRS/commit/50f6b7ed1862b09f9f3975e6880f3c44e10a6bd3) docs(readme): correct installation script paths *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T20:52:57+08:00*
- [f0f2453](https://github.com/HafiziRuslan/RasPiAPRS/commit/f0f24536d7fe2d096bceb3fa6b4c846405f0f66d) docs(readme): simplify systemctl status command *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T20:51:35+08:00*
- [e8f0a5c](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8f0a5cc598671a666bb1ee869fa80c24e09cb04) docs(readme): update service installation instructions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-02T21:19:01+08:00*
- [b8b0dc1](https://github.com/HafiziRuslan/RasPiAPRS/commit/b8b0dc1325ea86bbd785cd549e703bd884ceb33d) Update README and rpiaprs.py: enhance documentation clarity and add default APRS-IS server settings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:01:00+08:00*

### ⚡ Performance in beta4

- [44d7103](https://github.com/HafiziRuslan/RasPiAPRS/commit/44d71030d45ccc1463e6b188faea01f866c524f3) perf(beaconing): increase header send interval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T09:24:20+08:00*
- [a29b4fc](https://github.com/HafiziRuslan/RasPiAPRS/commit/a29b4fc7a77313d42dfb7023839ccce5204d6b2a) perf(ci): suppress git and uv output in main script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T12:17:31+08:00*
- [f2ce5d4](https://github.com/HafiziRuslan/RasPiAPRS/commit/f2ce5d40f4859c93efd60dc5637b7fedbbb14215) perf(telemetry): optimize telemetry string formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:39:26+08:00*
- [ea1d546](https://github.com/HafiziRuslan/RasPiAPRS/commit/ea1d546260fa5bde8b36d82666cb9890e444ce66) perf(config): adjust slow beaconing rate default *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T07:29:39+08:00*
- [2f5dfc3](https://github.com/HafiziRuslan/RasPiAPRS/commit/2f5dfc32eab3c04d7e9138c942b8073f1a504965) chore(script): update git pull logic to use directory owner *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T15:19:36+08:00*
- [b6fb062](https://github.com/HafiziRuslan/RasPiAPRS/commit/b6fb062cb0e49bab30b80a5ec24d1243ac1c9a19) perf(aprs): reduce precision for some telegram values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:19:20+08:00*
- [e4da69d](https://github.com/HafiziRuslan/RasPiAPRS/commit/e4da69db4ae46ad50556d8a8fbd1e3d16f00d23a) perf(aprs): reduce precision for some EQNS values *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T06:16:22+08:00*
- [cbd32f3](https://github.com/HafiziRuslan/RasPiAPRS/commit/cbd32f32ddc01f0eabdbc621564ea2ab050c5959) perf(monitoring): remove unnecessary rounding in system metric calculations *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T05:21:01+08:00*
- [caceab1](https://github.com/HafiziRuslan/RasPiAPRS/commit/caceab19e64a3fb5c22970fe90f11e06b977f0f4) perf(main): improve ais message sending efficiency *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T19:25:12+08:00*
- [51c65e8](https://github.com/HafiziRuslan/RasPiAPRS/commit/51c65e8057945dd77de5747b5875736f7e02d655) perf(raspiaprs): adjust random sleep duration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T22:52:23+08:00*
- [84911fc](https://github.com/HafiziRuslan/RasPiAPRS/commit/84911fc8271cd0142db099f5a1cdfa622316ad98) perf(disk, memory): optimize disk and memory usage calculation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-09T01:26:56+08:00*
- [47cef97](https://github.com/HafiziRuslan/RasPiAPRS/commit/47cef9783adb364e14842edabdaf8f0e5f5e40f7) Implement code changes to enhance functionality and improve performance *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-15T00:17:29+08:00*

### 🎨 Styling in beta4

- [f919b00](https://github.com/HafiziRuslan/RasPiAPRS/commit/f919b00376f78ce805a8e173a8e4c8337ec7c312) style(status): bold telegram status metrics *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T17:03:49+08:00*
- [ed7085d](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed7085d6dbc084ce7271adf1e6ddd7578a343669) style(telegram): adjust message output style *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-31T00:01:19+08:00*
- [e5f4c0c](https://github.com/HafiziRuslan/RasPiAPRS/commit/e5f4c0c606b84ac73ce43d9f9f1fdbffbcf1a67e) style(status): add space after gpssat label *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:23:53+08:00*
- [c44e0f9](https://github.com/HafiziRuslan/RasPiAPRS/commit/c44e0f9f88646c7e136223264ceba2557349d449) style(formatting): add blank line after function definition *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T14:53:28+08:00*
- [cc061b1](https://github.com/HafiziRuslan/RasPiAPRS/commit/cc061b13eda0d15b146a93a1301dd6baeed53804) style(config): use nanosecond precision for timestamps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:12:47+08:00*
- [1256cd4](https://github.com/HafiziRuslan/RasPiAPRS/commit/1256cd44cc2b0cbcd46a6ce1e499d35aa8554b28) style(formatting): standardize indentation and code formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T23:26:39+08:00*
- [cfea409](https://github.com/HafiziRuslan/RasPiAPRS/commit/cfea409b2a007c6209ed1fe4b5a5f1c2a14a2d14) style(logging): update telegram log message formatting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T05:55:47+08:00*

### 🧪 Testing in beta4

- [87ad872](https://github.com/HafiziRuslan/RasPiAPRS/commit/87ad872146e7861b80861b5e2fc1e7b5a8f90529) test(gps): expand gps data fields in test utility *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T03:37:13+08:00*
- [325a882](https://github.com/HafiziRuslan/RasPiAPRS/commit/325a8829ea5e11f59a69b1c016d2a76bd323cd78) chore(script): add git pull to main script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T03:20:40+08:00*
- [b405cd0](https://github.com/HafiziRuslan/RasPiAPRS/commit/b405cd01f09d06a2ae617f58b7003063c1311f5b) ci(release): use latest version tag of deploy *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T00:12:25+08:00*
- [0a3cf62](https://github.com/HafiziRuslan/RasPiAPRS/commit/0a3cf623c18ff66a62758bb0b49fe9131f4db113) ci(release): add deploy job for beta tag *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-18T00:10:00+08:00*
- [b4ec3cf](https://github.com/HafiziRuslan/RasPiAPRS/commit/b4ec3cf0300a87986ff57106459f3705f84863c9) test(gps): simplify gps data retrieval *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T18:54:06+08:00*
- [9800215](https://github.com/HafiziRuslan/RasPiAPRS/commit/980021522d54ff2115a617c5c176345ab793cc6b) test(gps): improve gpsd data handling *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T18:51:42+08:00*
- [5dae7f6](https://github.com/HafiziRuslan/RasPiAPRS/commit/5dae7f6969c22363ca647e695131c60e64f3ce9c) ci(release): update GitHub Actions versions *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T18:28:46+08:00*

### ⚙️ Miscellaneous Tasks in beta4

- [349e7ea](https://github.com/HafiziRuslan/RasPiAPRS/commit/349e7eaf74a3a89aeebab5d31d9ab5a3ce158d9b) chore(aprs-is): add logging on successful connection *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-30T19:04:02+08:00*
- [656200f](https://github.com/HafiziRuslan/RasPiAPRS/commit/656200fef40f456a68424c752725362c5dcd6436) chore(config): remove unused APRS path logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T15:16:25+08:00*
- [339de49](https://github.com/HafiziRuslan/RasPiAPRS/commit/339de49bfee44098b9eb6e05c2f796a2a836b1ce) chore(logging): temporarily silence external library warnings *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T14:06:50+08:00*
- [cae3045](https://github.com/HafiziRuslan/RasPiAPRS/commit/cae3045b369f3ca639e441e7fb10f7377877cfb6) chore(config): remove whitespace around '=' in default env file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-28T12:09:53+08:00*
- [6cfe3d0](https://github.com/HafiziRuslan/RasPiAPRS/commit/6cfe3d0a286fe56a1269420fd16cb5bc03d7f30a) chore(logging): adjust logging levels for GPS and IP lookups *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T09:11:44+08:00*
- [70628fa](https://github.com/HafiziRuslan/RasPiAPRS/commit/70628fae0c9096a457762ced7567c3158a619066) chore(config): add millisecond precision to log timestamps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T06:05:05+08:00*
- [4e5eae4](https://github.com/HafiziRuslan/RasPiAPRS/commit/4e5eae4e0ab8e1b6e781c1515bf005365c8ebb28) chore(dev): temporarily disable data sending *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:54:36+08:00*
- [dd78d9d](https://github.com/HafiziRuslan/RasPiAPRS/commit/dd78d9d913f31638374f8c6911ef61e8e14c3cb3) build(cliff): enhance changelog template output *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-27T05:09:42+08:00*
- [1077229](https://github.com/HafiziRuslan/RasPiAPRS/commit/1077229d79c2c28975264cfa4312fa8185648a94) chore(scripts): add autostash to git pull *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-26T16:32:10+08:00*
- [f458dd8](https://github.com/HafiziRuslan/RasPiAPRS/commit/f458dd85264de702d31175900fac9f78ad5415ba) build(deps): bump psutil and update sbom *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T23:26:13+08:00*
- [9437440](https://github.com/HafiziRuslan/RasPiAPRS/commit/94374405b5a63e464c58e96edca50b950fd3c57f) chore(license): switch project license to gpl-3.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T10:11:38+08:00*
- [f7afdac](https://github.com/HafiziRuslan/RasPiAPRS/commit/f7afdac0437a64fb2fb6062a321b8257c798bcc4) chore(scripts): remove mmcli location retrieval script *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-25T06:42:38+08:00*
- [60a9f42](https://github.com/HafiziRuslan/RasPiAPRS/commit/60a9f42d9601336714a4e60a9769e521e70237f9) ci(workflow): update auto-merge trigger logic *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T15:42:37+08:00*
- [e8d075b](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8d075b247dd1c8d0c1e4fa5ca7a132e747442b2) build(deps): bump psutil from 7.1.3 to 7.2.0 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T15:37:30+08:00*
- [3a104eb](https://github.com/HafiziRuslan/RasPiAPRS/commit/3a104eb01428d601a082765a9d8c9bb7ac034cf9) chore(cliff): adjust changelog template whitespace *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T15:23:51+08:00*
- [58e559f](https://github.com/HafiziRuslan/RasPiAPRS/commit/58e559f696c5b8fe86ccb41a6b10142297dd6199) build(deps): update humanize and add lock files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-24T03:02:03+08:00*
- [7df6495](https://github.com/HafiziRuslan/RasPiAPRS/commit/7df6495be779b2faca1145464cd6ff9686706936) chore(cliff): update changelog template layout *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-23T07:02:04+08:00*
- [2fe2d84](https://github.com/HafiziRuslan/RasPiAPRS/commit/2fe2d849eca3ab4f0fb9beed797b391c7eee2449) chore(release): bump version to v0.1-beta.4 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-23T06:46:58+08:00*
- [9c45e60](https://github.com/HafiziRuslan/RasPiAPRS/commit/9c45e605a7008daa01f42b002915780fe04b398c) chore(cliff): improve changelog layout and commit filtering *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T19:26:39+08:00*
- [94dc7fb](https://github.com/HafiziRuslan/RasPiAPRS/commit/94dc7fbbcdf30ef8c118ec87f16a7ad0268eff8d) chore(version): bump raspiaprs to 0.1b3 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T18:56:19+08:00*
- [1a53f2e](https://github.com/HafiziRuslan/RasPiAPRS/commit/1a53f2e08369d2cf97f807419f7753e0c6fd7e74) chore(scripts): disable automatic git pull *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T03:48:31+08:00*
- [0c4bc70](https://github.com/HafiziRuslan/RasPiAPRS/commit/0c4bc700eb08b4b66a8d28d3f5471a836fbea7bc) chore(cliff): update date format in changelog template *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T03:15:03+08:00*
- [ccb5647](https://github.com/HafiziRuslan/RasPiAPRS/commit/ccb5647098b64f49dd77ea663782ee9a35829d1e) chore(cliff): enhance changelog template *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T03:07:50+08:00*
- [0238e7d](https://github.com/HafiziRuslan/RasPiAPRS/commit/0238e7d4cf7d10f20c0801b9dd2875031570032d) ci(workflow): update merge schedule cron expression *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-22T00:13:02+08:00*
- [fd0ae3d](https://github.com/HafiziRuslan/RasPiAPRS/commit/fd0ae3d68c0278d356dae3bb1c63c86bb9826c62) build(version): bump version to 0.1-beta.3 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-21T02:42:34+08:00*
- [0cd637e](https://github.com/HafiziRuslan/RasPiAPRS/commit/0cd637e74d2f4867bf77e0eedb3651aa4ad8a249) chore(config): update default aprsis radius filter *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T18:40:00+08:00*
- [09c351a](https://github.com/HafiziRuslan/RasPiAPRS/commit/09c351a96e3c13ea8028d7913ab2920daa4ea729) chore(config): add comprehensive gitignore *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-19T03:05:42+08:00*
- [facedf9](https://github.com/HafiziRuslan/RasPiAPRS/commit/facedf97e4f520f9f116e138d11da29607755ed1) chore(logging): improve logging configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T23:42:26+08:00*
- [64e72c9](https://github.com/HafiziRuslan/RasPiAPRS/commit/64e72c9c99f281b0d98b7e1c246db1e71715081c) chore(ci): remove unnecessary push trigger for changelog workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T20:31:49+08:00*
- [e292f78](https://github.com/HafiziRuslan/RasPiAPRS/commit/e292f784a1a12c5f534c67b762ca0a11af3ce758) ci(workflows): update CI workflows for repository synchronization *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-17T16:37:15+08:00*
- [fb9d90f](https://github.com/HafiziRuslan/RasPiAPRS/commit/fb9d90f9898020ec0da2f3745945aa7b8e408f8b) chore(main.sh): clear extra spacing in log *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T09:05:44+08:00*
- [183ec5a](https://github.com/HafiziRuslan/RasPiAPRS/commit/183ec5ab21fee4941fd44c47842ab7cf687fa50c) chore(main.sh): improve uv installation message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T08:50:11+08:00*
- [d699180](https://github.com/HafiziRuslan/RasPiAPRS/commit/d6991803e921a7941a1181c06f89e3413b9a940e) chore(uv): remove uv self update *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T04:09:40+08:00*
- [b525c0d](https://github.com/HafiziRuslan/RasPiAPRS/commit/b525c0da1997fec50a3bffb01d75b2997cf5abdf) chore(install): remove uv shell completion setup *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T04:07:28+08:00*
- [16b23bc](https://github.com/HafiziRuslan/RasPiAPRS/commit/16b23bc0a2e9b71c702521525716b31b0a37b8b5) chore(scripts): improve shell script output and activation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T02:47:56+08:00*
- [850088b](https://github.com/HafiziRuslan/RasPiAPRS/commit/850088bc6b1d8b307298e15b4f6e28924ab29259) chore(scripts): update uv install message *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-11T02:15:16+08:00*
- [080b73e](https://github.com/HafiziRuslan/RasPiAPRS/commit/080b73e1634f31c540829569d5d8e2b8de2ae330) chore(ci): remove changelog-ci-config.yaml *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T23:22:14+08:00*
- [2bd4310](https://github.com/HafiziRuslan/RasPiAPRS/commit/2bd43109774d56624af6f7fb110a5bcf469b2ff3) build(release): add main.sh to release artifacts *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T22:12:25+08:00*
- [1b71c8b](https://github.com/HafiziRuslan/RasPiAPRS/commit/1b71c8b8f79dd4a88557b6c6b0456fbb71ea0b86) chore(ci): update cliff.toml path in release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T21:50:14+08:00*
- [cb99720](https://github.com/HafiziRuslan/RasPiAPRS/commit/cb997207c659667a8fffee8e91f78f3e7e1f08c5) chore(ci): update git-cliff configuration path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T20:47:44+08:00*
- [57ce085](https://github.com/HafiziRuslan/RasPiAPRS/commit/57ce0858bd24eb8983b1651fcc6efd49e72b0621) ci(release): restructure workflow jobs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T20:39:10+08:00*
- [5967feb](https://github.com/HafiziRuslan/RasPiAPRS/commit/5967febde5c4a37d5b4a2a3df7dd5aec1cd3bac8) build(ci): include requirements and environment file in release *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:32:20+08:00*
- [7ffa385](https://github.com/HafiziRuslan/RasPiAPRS/commit/7ffa385b7c3bc6fc2cbc6b9ff1fe71d936f0f692) build(ci): simplify release asset upload *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:29:01+08:00*
- [74f4aaf](https://github.com/HafiziRuslan/RasPiAPRS/commit/74f4aaf8337b5575a6ad14792d9b2bafd4f075b4) build(ci): adjust file paths in release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T19:08:45+08:00*
- [85e3eb5](https://github.com/HafiziRuslan/RasPiAPRS/commit/85e3eb5c5744c0dbab33753aebc7bfc78961d14c) build(ci): update release workflow to use workspace path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T18:43:47+08:00*
- [068aeab](https://github.com/HafiziRuslan/RasPiAPRS/commit/068aeab08cf1944de71550a9281696476054fa3f) chore(ci): migrate release workflow to use git-cliff *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T18:25:23+08:00*
- [51de086](https://github.com/HafiziRuslan/RasPiAPRS/commit/51de08621ebb99ca69041bc8e7b0c0b4db94dd07) ci(pre-release): switch changelog generation action *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T12:24:47+08:00*
- [a5f1b42](https://github.com/HafiziRuslan/RasPiAPRS/commit/a5f1b4283d0e4065fa93404621d5eaa8cf0a7273) ci(pre-release): set explicit release version in workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T12:16:51+08:00*
- [d200440](https://github.com/HafiziRuslan/RasPiAPRS/commit/d200440b627843066bc7be1755ac49ec641bcda8) ci(workflow): switch to changelog-ci action *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-10T12:14:38+08:00*
- [be1611c](https://github.com/HafiziRuslan/RasPiAPRS/commit/be1611c737edf09e2aa7c2c72b386fb6459310bf) ci(pre-release): remove redundant body append setting *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:29:52+08:00*
- [3cb2336](https://github.com/HafiziRuslan/RasPiAPRS/commit/3cb2336ff805eea471e6c730efe53225a0404226) chore(ci): remove deprecated changelog configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:28:11+08:00*
- [733e8e5](https://github.com/HafiziRuslan/RasPiAPRS/commit/733e8e5d0055c70866494bc1a0d3e05b6c5dc46c) ci(workflow): replace changelog generation action *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:15:11+08:00*
- [bebadcc](https://github.com/HafiziRuslan/RasPiAPRS/commit/bebadcc118cdc0092de5eabf171c0118f8759469) ci(pre-release): adjust changelog action input *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:11:33+08:00*
- [7bc4869](https://github.com/HafiziRuslan/RasPiAPRS/commit/7bc4869d652c2ce06f167151b12b25ba3f5f20a0) chore(ci): adjust changelog action tag range *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:09:10+08:00*
- [96a1576](https://github.com/HafiziRuslan/RasPiAPRS/commit/96a1576d04a58c09905f53a6fab1d3f28e5014a2) ci(pre-release): use GITHUB_TOKEN for changelog action *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:06:10+08:00*
- [2ee28dd](https://github.com/HafiziRuslan/RasPiAPRS/commit/2ee28dd754df2cfef90a342451b7956dc35ae35b) ci(pre-release): improve changelog generation workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T23:02:17+08:00*
- [1977e0b](https://github.com/HafiziRuslan/RasPiAPRS/commit/1977e0b288bbaf3c77a7d502e940a22da8bd4915) ci(release): adjust pre-release workflow condition *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T22:43:15+08:00*
- [504a5da](https://github.com/HafiziRuslan/RasPiAPRS/commit/504a5da0a38d7965cce81342fff8451db2d72fb0) chore(ci): remove changelog workflow and update release process *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T22:40:42+08:00*
- [ed83c39](https://github.com/HafiziRuslan/RasPiAPRS/commit/ed83c39286d062bde42dc6bc46993d80cd75d1a9) ci(workflows): update changelog flow type *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T04:15:25+08:00*
- [e295194](https://github.com/HafiziRuslan/RasPiAPRS/commit/e295194171c09b4c49cf3632d94d38c104a5ea75) ci(workflows): update github actions workflow names and steps *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T04:13:13+08:00*
- [c90811d](https://github.com/HafiziRuslan/RasPiAPRS/commit/c90811d0c9c6e9631167e2dd943ef54929ba36c1) ci(workflow): include published event for changelog generation *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T04:08:22+08:00*
- [c55732a](https://github.com/HafiziRuslan/RasPiAPRS/commit/c55732ad859c141e6329854739bfe34741a7019f) ci(workflows): update github action versions and release files *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T04:05:35+08:00*
- [275afa8](https://github.com/HafiziRuslan/RasPiAPRS/commit/275afa876f5ca18702ef777b3327690b34f5b7ec) chore(ci): clean up unused and update GitHub workflows *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:49:59+08:00*
- [7109b3f](https://github.com/HafiziRuslan/RasPiAPRS/commit/7109b3ffac419ba3eab821209add91a0480d1ec9) ci(release): add pre-release workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:41:37+08:00*
- [9506102](https://github.com/HafiziRuslan/RasPiAPRS/commit/95061025377aa1ec3e7fe4b2376724cad16f5ca9) chore(ci): clean up obsolete and update workflow triggers *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:29:25+08:00*
- [2a9274e](https://github.com/HafiziRuslan/RasPiAPRS/commit/2a9274e3d3ff3312bbaed7a863e34e7bae6b966d) chore(ci): adjust changelog workflow configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:07:41+08:00*
- [4f73179](https://github.com/HafiziRuslan/RasPiAPRS/commit/4f73179eb7945fb98f65dfbb3c29203018ef4afb) ci(workflows): add auto approve workflow for bots *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T03:02:22+08:00*
- [ae1c38e](https://github.com/HafiziRuslan/RasPiAPRS/commit/ae1c38ed31d5d068814908845ff28e5e766d8146) ci(workflow): use commit hash as fallback release version *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T02:47:27+08:00*
- [575bdab](https://github.com/HafiziRuslan/RasPiAPRS/commit/575bdab2192c94101f30ca66948740b7f2fd654d) chore(ci): update changelog workflow inputs *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T02:42:53+08:00*
- [19f15a3](https://github.com/HafiziRuslan/RasPiAPRS/commit/19f15a32518a4182efebc9def32fd3942f7271e1) chore(ci): enable manual release version input in changelog workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T02:36:24+08:00*
- [2ead7fd](https://github.com/HafiziRuslan/RasPiAPRS/commit/2ead7fd002f9a253b04b087d0faa237261a9c5d4) chore(ci): disable manual release version input in workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T02:25:31+08:00*
- [aa3d3e2](https://github.com/HafiziRuslan/RasPiAPRS/commit/aa3d3e2930a02595bb103ed1550d39c9eaf3a664) chore(ci): remove redundant changelog step *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-09T02:19:27+08:00*
- [63297d1](https://github.com/HafiziRuslan/RasPiAPRS/commit/63297d16fa1694389d41c7d07a568e178bd31c4c) ci(pylint): remove pylint workflow *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T03:44:46+08:00*
- [81c1894](https://github.com/HafiziRuslan/RasPiAPRS/commit/81c1894df99def065ef69733db0fa4f617b9e431) chore(main): enhance logging and venv management *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-04T01:15:32+08:00*
- [f5e6f93](https://github.com/HafiziRuslan/RasPiAPRS/commit/f5e6f93b407d7fe0b3675db583fd0665707bf27a) chore(config): remove logging of environment variables *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-03T17:51:16+08:00*
- [de74caf](https://github.com/HafiziRuslan/RasPiAPRS/commit/de74caf4b168cae07da8f4339ce0cfda1948aad9) chore(gitignore): update gitignore file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:05:39+08:00*
- [2ff9cf5](https://github.com/HafiziRuslan/RasPiAPRS/commit/2ff9cf554d310a60a1d1d3f130ee862a61c8eefb) chore(gitignore): add log folder to gitignore *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T04:04:53+08:00*
- [ebe40ad](https://github.com/HafiziRuslan/RasPiAPRS/commit/ebe40addae2ebe9c573904f25c679b7042ef2d80) chore(gitignore): update .gitignore file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T03:46:01+08:00*
- [b1a997b](https://github.com/HafiziRuslan/RasPiAPRS/commit/b1a997b01608fdcff11232e644b4c8234cd5d092) chore(gitignore): add vscode and logs to gitignore *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T03:33:05+08:00*
- [129248e](https://github.com/HafiziRuslan/RasPiAPRS/commit/129248ecf63f4ac93c2a5e5bfbb19f0b16374e49) chore(config): enhance logging and file path *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-12-02T03:32:39+08:00*
- [e709a16](https://github.com/HafiziRuslan/RasPiAPRS/commit/e709a16e4005f8e51e7042ddbd6d70c6671db0a6) chore(systemd): configure service restart behavior *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-24T13:41:44+08:00*
- [0870ee5](https://github.com/HafiziRuslan/RasPiAPRS/commit/0870ee52ffb457bd00c22f5abeb511da12babd56) chore(script): remove raspiaprs.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-22T03:44:37+08:00*
- [731f8bf](https://github.com/HafiziRuslan/RasPiAPRS/commit/731f8bfafeee8fda35c58d8341cc94c650a18524) chore(gitignore): update .gitignore file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:18:39+08:00*
- [13d3011](https://github.com/HafiziRuslan/RasPiAPRS/commit/13d30118d0558382ecfb704415a6f3bf75b0caaf) chore(gitignore): update .gitignore file *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:12:56+08:00*
- [f9bc7b7](https://github.com/HafiziRuslan/RasPiAPRS/commit/f9bc7b7498ccef6c0ab856c791daf01b4768fada) chore(main): rename raspiaprs.py to main.py *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:11:51+08:00*
- [c4b03c9](https://github.com/HafiziRuslan/RasPiAPRS/commit/c4b03c9f4bf643d7a3fec61c0bac105c881ea909) build(deps): add new project dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-14T07:43:16+08:00*
- [a768387](https://github.com/HafiziRuslan/RasPiAPRS/commit/a7683873d9094f6721d9846bc7dac65e366b28df) chore(gitignore): add .vscode to gitignore *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-23T23:40:51+08:00*
- [e8bbb02](https://github.com/HafiziRuslan/RasPiAPRS/commit/e8bbb02cd8c76d007b44047b1cb7b09fd056464d) chore(raspiaprs): reorganize file path definitions and clean up unused code *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-12T02:57:08+08:00*
- [2274f6a](https://github.com/HafiziRuslan/RasPiAPRS/commit/2274f6a996e5182336e50b6d94f1ef9ff8e727ad) chore(systemd): improve raspiaprs.service configuration *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T19:55:53+08:00*
- [2169f24](https://github.com/HafiziRuslan/RasPiAPRS/commit/2169f24ecafb2df538397aac6c568ee448fea7e0) chore(scripts): remove unused import *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T05:10:20+08:00*
- [548a32b](https://github.com/HafiziRuslan/RasPiAPRS/commit/548a32bcda7e56ee1c7b34e8d4562d65e76f5b34) chore(raspiaprs.py): simplify DMR master logging *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-04T04:56:55+08:00*
- [f82f4a2](https://github.com/HafiziRuslan/RasPiAPRS/commit/f82f4a2484dcebe17a9e3060acf3378bd2f5c2a3) chore(files): update file paths and remove sleep from service *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-09-03T20:50:06+08:00*
- [d060aa6](https://github.com/HafiziRuslan/RasPiAPRS/commit/d060aa67855dd63483b5a0e4321df68d05e81d90) build(systemd): delay raspiaprs start *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-28T15:24:22+08:00*
- [7e7da6e](https://github.com/HafiziRuslan/RasPiAPRS/commit/7e7da6ec6048bdbb4a24671a3d62bacb13739979) Update rpiaprs.conf: clarify altitude comment to specify AGL (Above Ground Level) *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-20T14:22:57+08:00*
- [ad7a3e4](https://github.com/HafiziRuslan/RasPiAPRS/commit/ad7a3e434fb1d25b0f1e1e30b0c76984ae432727) Update uptime display format: abbreviate time units and remove unnecessary precision *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T22:20:41+08:00*
- [d940085](https://github.com/HafiziRuslan/RasPiAPRS/commit/d94008562c2c0c0e959bb2a2c352a5eba24ad3aa) Remove aprstar.py file: eliminate unused code and dependencies *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-08-14T12:23:17+08:00*
- [973bb0a](https://github.com/HafiziRuslan/RasPiAPRS/commit/973bb0ad852e455b57d15e537120f73fa9b18cda) The symbol and symbol table can be speicified in the config *by [@0x9900](https://github.com/0x9900) on 2020-05-24T00:57:16+08:00*

### ◀️ Revert in beta4

- [7256ea7](https://github.com/HafiziRuslan/RasPiAPRS/commit/7256ea7477412d40292fa3c7416c801a1f0e3e21) revert to ec381c1 *by [@HafiziRuslan](https://github.com/HafiziRuslan) on 2025-11-20T12:39:09+08:00*

---

generated using git-cliff on 2026-12-16T13:34:15.523113657+08:00
