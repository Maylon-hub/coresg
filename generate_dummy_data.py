import os
import numpy as np
from sklearn.datasets import make_blobs

def generate_data(n_samples, n_features, n_centers, output_dir, explicit_filename=None):
    if explicit_filename:
        filename = explicit_filename
    else:
        filename = f"{n_features}d-{n_samples}n-{n_centers}c.dat"
    filepath = os.path.join(output_dir, filename)
    
    print(f"Generating {filepath}...")
    
    X, _ = make_blobs(n_samples=n_samples, n_features=n_features, centers=n_centers, random_state=42)
    
    np.savetxt(filepath, X, delimiter=' ')

def main():
    output_dir = "data/dataset-handl"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate files mapping to 1n, 5n, 10n names but with different sizes
    # 32d-1n-30c.dat -> 100 points
    generate_data(100, 32, 30, output_dir, "32d-1n-30c.dat")
    
    # 32d-5n-30c.dat -> 500 points
    generate_data(500, 32, 30, output_dir, "32d-5n-30c.dat")
    
    # 32d-10n-30c.dat -> 1000 points
    generate_data(1000, 32, 30, output_dir, "32d-10n-30c.dat")
    
    print("Dummy data generation complete.")

if __name__ == "__main__":
    main()
