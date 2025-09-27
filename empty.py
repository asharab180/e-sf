# Program: Set Symmetric Difference

def main():
    # Define two sets
    set1 = {"apple", "banana", "cherry"}
    set2 = {"banana", "cherry", "date", "fig"}
    
    # Find symmetric difference
    result = set1 ^ set2
    
    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Symmetric Difference:", result)

if __name__ == "__main__":
    main()
