#!/usr/bin/env python3

# Dependencies: python3, yt-dlp, ffmpeg

import os
import re
import sys 
from pathlib import Path
import shutil 
import subprocess

class Download():
    def __init__(self, temp_dir, desination, song_format):
        self.temp_dir = temp_dir
        self.desination = desination
        self.song_format = song_format
        os.makedirs(self.temp_dir, exist_ok=True)
        os.makedirs(self.desination, exist_ok=True)

    def url(self, input_url):
        match = re.search("(https://www.)(.+)(\.)", input_url)

        if match.group(2) is None:
            match = re.search("(http://www.)(.+)(\.)", input_url)
            if match.group(2) is None:
                exit("Can't parse URL")

        cut_url = ""
        if match.group(2) == "youtube":
            cut_url = input_url[0:43]

        if match.group(2) == "soundcloud":
            cut_url = input_url

        print("yt-dlp", "-x", f"--path {self.temp_dir}", cut_url)

        os.system(f"yt-dlp -x -t {self.song_format} --path {self.temp_dir} {cut_url}")
        self.manage_file()

    def manage_file(self):
        temp_dir_contents = os.listdir(self.temp_dir)

        if len(temp_dir_contents) != 1:
            exit("File wasn't downloaded")

        file_name = temp_dir_contents[0]
        file = self.temp_dir + file_name

        print("- Press ENTER to use the name from the source.")
        print("- Don't include any file extensions.")
        input_name = input("File name >")
        
        new_file = ""
        if input_name != "":
            new_file = self.temp_dir + f"{input_name}.{self.song_format}"
        else:
            cut_file_name = file_name[:-18]
            new_file = self.temp_dir + f"{cut_file_name}.{self.song_format}"

        shutil.move(file, new_file)
        file = new_file

        print("\nMetadata:")
        print("- Press enter to skip")

        temp_output = self.temp_dir + f"temp.{self.song_format}"

        title = str(input("Song name/title >"))
        if title != "":
            subprocess.run(["ffmpeg", "-i", f"{file}", "-metadata", f"title={title}", "-codec copy", f"{temp_output}"])
            shutil.move(temp_output, file)

        artist = str(input("Song artist >"))
        if artist != "":
            subprocess.run(["ffmpeg", "-i", f"{file}", "-metadata", f"artist={artist}", "-codec copy", f"{temp_output}"], shell=True)
            shutil.move(temp_output, file)

        shutil.move(file, self.desination)
        print("end")

    def __del__(self):
        shutil.rmtree(self.temp_dir)

def main():
    temp_dir = "/tmp/music.py/"
    desination = Path.home() / "Music"
    song_format = "mp3" # or "aac"
    down = Download(temp_dir, desination, song_format)

    if len(sys.argv) < 2:
        print("\nNo URL supplied :(")
        exit("Example usage -> python3 music.py \"https::/youtube.com/...\"")

    down.url(sys.argv[1])

main()
