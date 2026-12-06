ENTRY_LINE = "The alert will fire at 2am and I'll be asleep, which counts as handling it — incident response is just triage, and sleep is triage."


def write_entry():
    import os

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    entry_text = ENTRY_LINE.strip()
    assert len(entry_text) <= 200, f"Entry line too long: {len(entry_text)} chars"

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w") as f:
        f.write(entry_text)

    print(f"Written: {entry_text}")
    print(f"Length: {len(entry_text)}")


if __name__ == "__main__":
    write_entry()