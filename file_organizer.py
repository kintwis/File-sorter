from pathlib import Path
import sys
folder = Path(sys.argv[1])
print(type(folder))
file_type = {
    ".png" : "image",
    ".jpg" : "image",
    ".jpeg" : "image",
    ".gif" : "image",
    ".bmp" : "image",
    ".webp" : "image",
    ".svg" : "image",
    ".doc" : "document",
    ".docx" : "document",
    ".pdf" : "document",
    ".txt" : "document",
    ".xlsx" : "document",
    ".pptx" : "document",
    ".mp4" : "video",
    ".mov"  : "video",
    ".avi" : "video",
    ".mkv"  : "video",
    ".wmv"  : "video",
    ".wav" : "audio",
    ".mp3" : "audio",
    ".flac" : "audio",
    ".ogg" : "audio",
    ".aac" : "audio",
    ".py" : "code",
    ".js" : "code",
    ".html" : "code",
    ".css" : "code",
    ".java" : "code",
    ".cpp" : "code",
    ".zip" : "archives",
    ".rar" : "archives",
    ".7z" : "archives",
    ".tar" : "archives",
    ".gz" : "archives",
    ".cnp" : "projects",
    ".cwp" : "projects",
    ".godot" : "projects"
}

for file in folder.iterdir():
    if file.is_file():
        destination = folder / (file_type.get(file.suffix, "miscellaneous"))
        destination.mkdir(exist_ok=True)
        file.move_into(destination)
        