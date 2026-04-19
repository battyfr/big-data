import matplotlib.pyplot as plt
keys, counts = [], []
try:
    with open('results.txt', 'r') as f:
        for line in f:
            if '\t' in line:
                k, c = line.strip().split('\t')
                keys.append(k)
                counts.append(int(c))
    plt.figure(figsize=(10, 6))
    plt.bar(keys, counts, color='blue')
    plt.title('Hadoop Analysis: Musical Key Distribution')
    plt.savefig('output/music_analysis_chart.png')
    print("Success: Chart saved in output folder.")
except Exception as e: print(f"Error: {e}")
