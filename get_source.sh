#!/bin/bash
set -e

VERSION="1.3.0"
PKG_NAME="robin-map"
SRC_DIR="$(pwd)/source"
ARCHIVE_NAME="v${VERSION}.tar.gz"
DOWNLOAD_URL="https://github.com/Tessil/${PKG_NAME}/archive/refs/tags/${ARCHIVE_NAME}"
DEST_DIR="${SRC_DIR}/${PKG_NAME}-${VERSION}"

echo "📦 Downloading ${PKG_NAME} ${VERSION} from GitHub..."
mkdir -p "${SRC_DIR}"
cd "${SRC_DIR}"

if [ -d "${DEST_DIR}" ]; then
    echo "✅ Source already exists: ${DEST_DIR}"
    exit 0
fi

curl -L -o "${ARCHIVE_NAME}" "${DOWNLOAD_URL}"
tar -xf "${ARCHIVE_NAME}"
# No need to rename, extracted directory already has correct name
rm -f "${ARCHIVE_NAME}"

echo "✅ Downloaded and extracted to: ${DEST_DIR}"

