"""Compare three deduplication keys on a small, synthetic export."""


def first_rows(values, key):
    seen = set()
    output = []
    for value in values:
        identity = key(value)
        if identity not in seen:
            seen.add(identity)
            output.append(value)
    return output


if __name__ == "__main__":
    rows = ["A2", "a2", "A2", "B3", "B3"]
    for label, key in [("exact", str), ("casefold", str.casefold), ("trim", str.strip)]:
        print(label, first_rows(rows, key))
    boundary = ["A2", " A2", "A2 "]
    print("boundary exact", first_rows(boundary, str))
    print("boundary trim", first_rows(boundary, str.strip))
