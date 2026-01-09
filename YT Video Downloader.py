import os
import subprocess
from pathlib import Path

def main():
    # Ask for video IDs
    ids_input = input("Enter YouTube video IDs separated by spaces:\n> ")
    video_ids = ids_input.strip().split()

    # Set the fixed download directory
    download_path = Path("~/Downloads/YTDL/Downloaded Videos").expanduser()

    # Create the directory if it doesn't exist
    os.makedirs(download_path, exist_ok=True)

    # Empty the directory before downloading
    for file in download_path.iterdir():
        if file.is_file():
            file.unlink()
        elif file.is_dir():
            # Optional: remove subdirectories too
            import shutil
            shutil.rmtree(file)

    # Build full YouTube Shorts URLs
    urls = [f"https://youtube.com/shorts/{video_id}" for video_id in video_ids]

    # Build yt-dlp command with specific output path
    command = [
        "yt-dlp",
        "-S", "ext:mp4,res,codec:h264",
        "--merge-output-format", "mp4",
        "-P", str(download_path)
    ] + urls

    print("\nRunning yt-dlp with the following command:")
    print(" ".join(command))
    print(f"\nSaving videos to: {download_path}\n")

    # Run the command
    subprocess.run(command)

if __name__ == "__main__":
    main()