"""Generate a requirements.in file with top-level packages only."""
from importlib.metadata import distributions


def main()->None:
    """Generate requirements.in with top-level packages only."""
    # Load your list of essential packages
    with open("manual_requirements.txt") as f:
        top_packages = {line.strip().lower() for line in f if line.strip()}
        print(top_packages)
    # Get installed packages
    installed_packages = {d.metadata["Name"].lower(): d.version for d in distributions()}
    print(installed_packages)
    
    # Filter only top-level packages from your list
    with open("requirements.in", "w") as f:
        for pkg in top_packages:
            if pkg in installed_packages:
                f.write(f"{pkg}=={installed_packages[pkg]}\n")

if __name__ == "__main__":
    main()
