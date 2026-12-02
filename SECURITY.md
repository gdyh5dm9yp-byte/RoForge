# Security policy

This is an experimental alpha. Only the current alpha is considered for fixes;
there is no guaranteed response time or maintenance commitment.

RoForge reads local UTF-8 scripts. It does not execute Luau, resolve remote modules,
modify analyzed scripts, or make network requests. Installation may download Python
packages. It is not a security scanner or a sandbox. Large inputs may consume
significant memory or time; use bounded, trusted project directories.

Report vulnerabilities through the repository's private GitHub vulnerability
reporting feature if the owner has enabled it. If that option is unavailable,
open an issue asking the maintainer to establish a private reporting channel;
do not include exploit details, private code, or credentials in a public issue.
