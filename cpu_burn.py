import multiprocessing, math

def busy():
    x = 0.0
    while True:
        x = math.sqrt(x*x + 1.0)

def main():
    procs = []
    for _ in range(max(1, multiprocessing.cpu_count() // 2)):
        p = multiprocessing.Process(target=busy, daemon=True)
        p.start()
        procs.append(p)
    input("CPU load running... Press Enter to stop.\n")

if __name__ == "__main__":
    main()
