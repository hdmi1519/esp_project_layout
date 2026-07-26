# import lib.bootstrap
# only WIFI connection


REQUIRED_PACKAGES: list[str] = [
    "logging",
]


def install_dependencies() -> None:
    missing_packages: list[str] = []

    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg)
        except ImportError:
            missing_packages.append(pkg)

    if not missing_packages:
        return

    print(f"[BOOTSTRAP] Missing packages detected: {missing_packages}. Starting installation...")

    import mip

    for pkg in missing_packages:
        try:
            print(f"[BOOTSTRAP] Installing '{pkg}'...")
            mip.install(pkg)
            print(f"[BOOTSTRAP] Package '{pkg}' installed successfully!")
        except Exception as e:
            print(f"[BOOTSTRAP] Failed to install package '{pkg}': {e}")


install_dependencies()