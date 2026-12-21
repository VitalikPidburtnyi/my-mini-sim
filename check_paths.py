from pathlib import Path

print("CWD: ", Path.cwd())

print("Script location (__file__): ", __file__)
print("Script location (resolved): ", Path(__file__).resolve())

relative_path = Path("data/note.txt")
print("Relative path resolves to: ", relative_path.resolve())

relative_path.parent.mkdir(parents=True, exist_ok=True)
relative_path.write_text("A short sentence.")

content = relative_path.read_text()
print("Read back: ", content)
