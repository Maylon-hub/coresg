import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
import os
import glob
import re

def parse_results(filename):
    """
    Parses a results file (space separated) and returns a list of dictionaries.
    Assumes format: dataset kmax graph_time mst_time size total_time
    """
    data = []
    try:
        with open(filename, 'r') as f:
            for line in f:
                parts = line.strip().split()
                if not parts: continue
                
                # dataset kmax graph_time mst_time size total_time
                # parts[0] is dataset path
                dataset_path = parts[0]
                
                # Extract 'n' from dataset name "32d-10n-30c.dat" or similar
                # pattern: .*d-(\d+)n-.*
                match = re.search(r'd-(\d+)n-', dataset_path)
                if match:
                    n_points = float(match.group(1))
                else:
                    print(f"Could not extract n from {dataset_path}")
                    continue
                
                # Assuming the last column is total time (based on observation)
                # But wait, looking at handl-core-dataset.results content:
                # data... 60 0.003... 0.014... 3491 2.808...
                # 0: dataset
                # 1: kmax (60)
                # 2: time1?
                # 3: time2?
                # 4: size?
                # 5: total?
                
                total_time = float(parts[-1])
                
                data.append({
                    'n_points': n_points,
                    'total': total_time
                })
                
        return data
    except Exception as e:
        print(f"Error parsing {filename}: {e}")
        return []

def plot_runtime_vs_size(files_map, output_dir):
    """
    Plots Total Runtime vs Number of Points (n).
    files_map: dict of {label: filename}
    """
    plt.figure(figsize=(10, 6))
    
    for label, filename in files_map.items():
        if not os.path.exists(filename):
            print(f"Skipping {label}: {filename} not found.")
            continue
            
        data = parse_results(filename)
        if not data:
            continue
            
        # Sort by n_points
        data.sort(key=lambda x: x['n_points'])
        
        x = [d['n_points'] for d in data]
        y = [d['total'] for d in data]
        
        # Plot
        # Y axis: total time (seconds)
        # X axis: Number of Points
        plt.plot(x, y, marker='o', label=label)
        
    plt.xlabel('Number of Points')
    plt.ylabel('Time (s)')
    plt.title('Runtime vs Dataset Size')
    plt.legend()
    plt.grid(True)
    
    output_path = os.path.join(output_dir, 'runtime_vs_size.png')
    plt.savefig(output_path)
    print(f"Saved plot to {output_path}")

def main():
    output_dir = "plots/figures"
    os.makedirs(output_dir, exist_ok=True)
    
    # Define the files we want to compare
    files = {
        'CORE-SG': 'handl-core-dataset.results',
    }
    
    plot_runtime_vs_size(files, output_dir)

if __name__ == "__main__":
    main()
