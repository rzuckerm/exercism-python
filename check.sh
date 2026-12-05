#!/bin/bash
set -ex
files=$(cat .exercism/config.json | jq -r '.files.solution[]')
black -l 120 ${files}

if [ -e pylintrc ]
then
    pylint ${files}
else
    pylint --rcfile ../pylintrc ${files}
fi

pytest -vvl "${@}"
