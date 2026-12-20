from pathlib import Path

line = "'Fake it till you make it' — I faked being a plumber once; the ceiling still rains indoors."
Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
