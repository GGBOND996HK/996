#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/pjasicek/OpenClaw.git}"
REPO_DIR="${REPO_DIR:-OpenClaw}"
BUILD_DIR="${BUILD_DIR:-build}"
INSTALL_PREFIX="${INSTALL_PREFIX:-/usr/local}"

log() { printf '[openclaw-installer] %s\n' "$*"; }

if ! command -v git >/dev/null 2>&1; then
  log "Installing git/cmake/build dependencies..."
  sudo apt-get update
  sudo apt-get install -y git cmake build-essential libsdl2-dev libsdl2-mixer-dev libsdl2-image-dev
else
  log "Ensuring build dependencies are installed..."
  sudo apt-get update
  sudo apt-get install -y cmake build-essential libsdl2-dev libsdl2-mixer-dev libsdl2-image-dev
fi

if [[ ! -d "$REPO_DIR/.git" ]]; then
  log "Cloning OpenClaw from $REPO_URL"
  git clone "$REPO_URL" "$REPO_DIR"
else
  log "Repository already exists, pulling latest..."
  git -C "$REPO_DIR" pull --ff-only
fi

log "Configuring CMake"
cmake -S "$REPO_DIR" -B "$BUILD_DIR" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$INSTALL_PREFIX"

log "Building"
cmake --build "$BUILD_DIR" --config Release -j"$(nproc)"

log "Installing"
sudo cmake --install "$BUILD_DIR"

log "Done. If install succeeded, run OpenClaw from your applications menu or installed binary path."
