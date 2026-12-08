def main():
    counts = {} 
    common = []
    with open("input.txt", "r") as f:
        for line in f:
            line = line.rstrip("\n")
            if line in counts :
                counts[line] = counts[line] + 1
            else:
                counts[line] = 1  
        desc = {k: v for k, v in sorted(counts.items(), key=lambda item: item[1], reverse=True)}
        total = 1
        n = 0 
        
        for c in counts:
            while(n < 3):
                print(c)
                n = n + 1
if __name__ == "__main__":
    main()
