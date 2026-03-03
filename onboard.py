"""
Developer Onboarding Environment Check Script.

Checks:
- Python version
- Virtual environment
- Required packages
- Internet connectivity
- Disk space
- Generates and saves report
"""

import sys
import os
import time
import shutil
import subprocess
import argparse

MIN_PYTHON = (3, 10)


def check_python_version():
    """Check if Python version is >= 3.10."""
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    return version >= MIN_PYTHON, version_str


def check_virtual_env():
    """Check if running inside virtual environment."""
    return sys.prefix != sys.base_prefix


def check_package_installed(package_name):
    """Check if a package is installed."""
    try:
        __import__(package_name)
        return True
    except ImportError:
        return False


def install_package(package_name):
    """Install package using pip."""
    print(f"Installing {package_name}...")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", package_name],
        check=False,
    )


def check_internet():
    """Check internet connectivity."""
    try:
        import requests  # pylint: disable=import-outside-toplevel

        response = requests.get("https://www.google.com", timeout=5)
        return response.status_code == 200
    except Exception:  # pylint: disable=broad-except
        return False


def check_disk_space():
    """Check if free disk space >= 1GB."""
    total, used, free = shutil.disk_usage(os.getcwd())
    return free >= 1_000_000_000, free


def timed_check(function, *args):
    """Measure execution time of a function."""
    start = time.time()
    result = function(*args)
    end = time.time()
    return result, end - start


def generate_report(results):
    """Generate formatted report."""
    passed = sum(results.values())
    total = len(results)

    lines = ["=== Developer Onboarding Check ==="]

    for check_name, status in results.items():
        label = "PASS" if status else "FAIL"
        lines.append(f"[{label}] {check_name}")

    lines.append("-" * 40)
    lines.append(f"Result: {passed}/{total} checks passed")

    return "\n".join(lines)


def save_report(report_text):
    """Save report to file."""
    with open("setup_report.txt", "w", encoding="utf-8") as file:
        file.write(report_text)


def main():
    """Main execution function."""
    total_start = time.time()

    parser = argparse.ArgumentParser(
        description="Developer Onboarding Environment Check"
    )
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()

    results = {}

    if args.verbose:
        print("Running in VERBOSE mode")
        print(f"Python executable: {sys.executable}")
        print(f"Working directory: {os.getcwd()}")
        print()

    # ✅ Python Version Check
    version_data, duration = timed_check(check_python_version)
    valid_version, version_str = version_data
    results[f"Python version ({version_str})"] = valid_version

    if args.verbose:
        print(f"Python version check took {duration:.4f} seconds")

    # ✅ Virtual Environment Check
    venv_status, duration = timed_check(check_virtual_env)
    results["Virtual environment active"] = venv_status

    if args.verbose:
        print(f"Virtual env check took {duration:.4f} seconds")

    # ✅ Required Packages Check
    required_packages = ["pylint", "black", "numpy", "requests"]

    for package in required_packages:
        installed, duration = timed_check(check_package_installed, package)

        if not installed and args.fix:
            print(f"{package} not found. Attempting install...")
            install_package(package)
            installed = check_package_installed(package)

        results[f"{package} installed"] = installed

        if args.verbose:
            print(f"{package} check took {duration:.4f} seconds")

    # ✅ Internet Check
    internet_status, duration = timed_check(check_internet)
    results["Internet connectivity"] = internet_status

    if args.verbose:
        print(f"Internet check took {duration:.4f} seconds")

    # ✅ Disk Space Check
    disk_data, duration = timed_check(check_disk_space)
    disk_ok, free_space = disk_data
    results["Disk space >= 1GB"] = disk_ok

    if not disk_ok:
        print("WARNING: Less than 1GB free disk space!")

    if args.verbose:
        print(f"Disk check took {duration:.4f} seconds")
        print(f"Free disk space: {free_space / (1024**3):.2f} GB")

    # ✅ Generate Report
    report = generate_report(results)
    print("\n" + report)

    save_report(report)

    total_time = time.time() - total_start
    print(f"\nTotal execution time: {total_time:.4f} seconds")


if __name__ == "__main__":
    main()
