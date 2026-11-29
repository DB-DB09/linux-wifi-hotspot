#!/bin/bash
# Build an RPM of linux-wifi-hotspot from this source tree.
# Output: packaging/out/*.rpm
set -euo pipefail

HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$(dirname "$HERE")
NAME=linux-wifi-hotspot
VERSION=$(awk '/^Version:/{print $2}' "$HERE/$NAME.spec")
TOP=$(mktemp -d)
trap 'rm -rf "$TOP"' EXIT

mkdir -p "$TOP"/{SOURCES,SPECS,BUILD,RPMS,SRPMS}
tar -C "$(dirname "$SRC")" \
    --exclude="$(basename "$SRC")/build" \
    --exclude="$(basename "$SRC")/packaging/out" \
    --transform "s,^$(basename "$SRC"),$NAME-$VERSION," \
    -czf "$TOP/SOURCES/$NAME-$VERSION.tar.gz" "$(basename "$SRC")"

rpmbuild --define "_topdir $TOP" -ba "$HERE/$NAME.spec"

mkdir -p "$HERE/out"
find "$TOP/RPMS" "$TOP/SRPMS" -name '*.rpm' -exec cp {} "$HERE/out/" \;
ls -1 "$HERE/out"
