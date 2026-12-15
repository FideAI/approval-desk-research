#!/bin/sh
# Download immutable public records into a new directory without executing them.
set -eu
dest=${1:?Provide a new input directory}
mkdir -- "$dest"
mkdir -- "$dest/source" "$dest/evaluation"
source_url=https://raw.githubusercontent.com/alexchaomander/halo/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk
suite_url=https://huggingface.co/datasets/alexchaomander/approval-desk-halo-evaluation/resolve/f2ff5ae12e1a735eb1b9ba57db2510a4a314cfe9/suite.json
download() {
    curl -q --fail --silent --show-error --location --proto '=https' --max-time 60 --retry 2 --output "$dest/$1" "$2"
}
for file in approval_eval.py SHOWCASE.html paired-log.json; do
    download "source/$file" "$source_url/$file"
done
download evaluation/suite.json "$suite_url"
