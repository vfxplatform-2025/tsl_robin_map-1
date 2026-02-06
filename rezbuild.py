# -*- coding: utf-8 -*-
import os
import sys
import shutil

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def ensure_source(version, source_path):
    src_dir = os.path.join(source_path, "source", f"robin-map-{version}")
    if not os.path.exists(src_dir):
        print("❌ Source directory not found. Run get_source.sh first.")
        sys.exit(1)
    return src_dir

def copy_package_py(source_path, install_path):
    src_pkg = os.path.join(source_path, "package.py")
    dst_pkg = os.path.join(install_path, "package.py")
    if os.path.exists(src_pkg):
        shutil.copy(src_pkg, dst_pkg)
        print(f"📄 Copied package.py to {dst_pkg}")

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.3.0")
    src_dir = ensure_source(version, source_path)

    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/tsl_robin_map/{version}"
        clean_install_dir(install_path)

    include_src = os.path.join(src_dir, "include")
    include_dst = os.path.join(install_path, "include")
    os.makedirs(include_dst, exist_ok=True)
    shutil.copytree(include_src, include_dst, dirs_exist_ok=True)

    if "install" in targets:
        copy_package_py(source_path, install_path)

    print("✅ tsl_robin_map install completed.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path=os.environ["REZ_BUILD_INSTALL_PATH"],
        targets=sys.argv[1:]
    )

