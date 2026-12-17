# Harden Nginx, HTTPS Headers & Docker Setup

## Vulnerabilities closed

| # | Problem (before) | Fix (after) |
|---|---|---|
| 1 | Container ran as root | Created non-root appuser, added USER appuser |
| 2 | Single-stage FROM node:20 with build tools | Multi-stage build, pinned node:20.18.1-alpine, npm removed from final image |
| 3 | No health monitoring | Added HEALTHCHECK on /health |
| 4 | .env could be copied into the image | Added .dockerignore for .env, keys and .git |
| 5 | Nginx showed its version number | server_tokens off; |
| 6 | /.env could be downloaded publicly | location ~ /\. { deny all; } |
| 7 | No HTTPS and weak TLS | HTTP to HTTPS redirect, TLS 1.2/1.3 only, Mozilla intermediate ciphers |
| 8 | No security headers | HSTS, CSP with frame-ancestors none, X-Frame-Options DENY, nosniff, Referrer-Policy, all with always |
| 9 | Login open to brute force (MITRE T1110) | limit_req_zone 10 requests/min per IP on /api/auth/, burst 5, returns 429 |

## Verification evidence

### nginx -t

    /docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration
    /docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/
    /docker-entrypoint.sh: Launching /docker-entrypoint.d/10-listen-on-ipv6-by-default.sh
    10-listen-on-ipv6-by-default.sh: info: Getting the checksum of /etc/nginx/conf.d/default.conf
    10-listen-on-ipv6-by-default.sh: info: Enabled listen on IPv6 in /etc/nginx/conf.d/default.conf
    /docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh
    /docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh
    /docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh
    /docker-entrypoint.sh: Configuration complete; ready for start up
    nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
    nginx: configuration file /etc/nginx/nginx.conf test is successful

### Hadolint

    -:19 DL3066 [92minfo[0m: Non-numeric user-id may not be resolvable by host system
