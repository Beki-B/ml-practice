def normalize(values):
    """scale a list of numbers to the range 0-1."""
    lo,hi = min(values), max(values)
    if hi == lo:
        return[0.0 for _ in values]
    return [(v-lo)/(hi-lo) for v in values]
if __name__ == "__main__":
    print(normalize([10,20,30,40]))