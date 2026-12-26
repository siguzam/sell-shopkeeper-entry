from pathlib import Path
import os


entry_path = Path(__file__).with_name("entry.txt")
entry = entry_path.read_text()
assert entry.strip(), "entry.txt must not be empty"
assert len(entry) <= 1000, "entry.txt must be at most 1000 characters"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry)
print(len(entry))
