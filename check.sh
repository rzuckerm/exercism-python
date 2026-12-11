#!/bin/bash
set -ex
files=$(cat .exercism/config.json | jq -r '.files.solution[]')
black -l 120 ${files}
pylint --rc-file "$(dirname "$0")/pylintrc" ${files}
pytest -vvl "${@}"
