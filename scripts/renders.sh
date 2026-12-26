#!/bin/bash
# alle vaste beelden naar renders/: camera, zon (richting,hoogte), belichting, formaat
cd "$(dirname "$0")"; printf '%s\n' "geheel 200,38 -.05 1200x1500" "plein 205,40 -.05 1400x1050" "draak 200,38 -.05 1200x1200" "joris 200,38 -.05 1100x1400" "lucht 215,42 -.1 1400x1100" "lucht_west 215,42 -.1 1400x1100" "achter 300,42 -.05 1400x1050" "steeg 110,42 -.05 1400x1050" |
xargs -P 2 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
