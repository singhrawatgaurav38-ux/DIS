import sys
import subprocess
import os
from pathlib import Path

# Reconfigure UTF-8 encoding for Windows terminal compatibility
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

def is_venv():
    """Check if script is running inside a virtual environment."""
    return sys.prefix != sys.base_prefix

def upgrade_pip():
    """Upgrade pip to the latest version."""
    print("🔄 Upgrading pip...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        print("✅ Pip upgraded successfully.")
    except subprocess.CalledProcessError as e:
        print(f"⚠️ Failed to upgrade pip: {e}")

def install_requirements(requirements_file="requirements.txt"):
    """Install packages from requirements.txt."""
    req_path = Path(requirements_file)
    
    if not req_path.exists():
        print(f"❌ Error: '{requirements_file}' file not found in current directory.")
        sys.exit(1)

    print(f"\n📦 Installing dependencies from {requirements_file}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(req_path)])
        print("\n✅ All dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Installation failed with error: {e}")
        sys.exit(1)

def verify_installations():
    """Verify critical packages to ensure everything works."""
    critical_packages = ["streamlit", "groq", "pandas", "numpy", "plotly", "gtts", "dotenv"]
    print("\n🔍 Verifying critical packages...")
    
    missing = []
    for pkg in critical_packages:
        try:
            __import__(pkg)
            print(f"  ✓ {pkg}: Available")
        except ImportError:
            missing.append(pkg)
            print(f"  ✗ {pkg}: Missing")

    if missing:
        print(f"\n⚠️ Warning: Missing packages: {', '.join(missing)}")
    else:
        print("\n🚀 All core modules verified successfully! Ready for Story 4.")

if __name__ == "__main__":
    print("=" * 50)
    print("AgriGuard AI - Dependency Installer")
    print("=" * 50)

    if not is_venv():
        print("⚠️ Warning: Virtual environment active nahi hai.")
        print("Virtual environment activate karne ke baad yeh script chalana recommended hai.")
        # If run non-interactively or in automated runs, handle input safely
        try:
            confirm = input("Aage badhna chahte hain? (y/n): ").strip().lower()
        except EOFError:
            confirm = 'y'
        if confirm != 'y':
            sys.exit(0)

    upgrade_pip()
    install_requirements("requirements.txt")
    verify_installations()
