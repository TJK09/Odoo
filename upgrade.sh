#!/bin/sh
docker compose exec web /entrypoint.sh odoo -d Taimur_Testing -u repair_request --stop-after-init --no-http && docker compose restart web
