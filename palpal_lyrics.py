import time
import sys

def read_lyrics(file_path):
    with open(file_path, 'r') as file:
        lyrics = file.readlines()
    return lyrics

def display_lyrics(lyrics, delay=0.5):
    for line in lyrics:
        print(line.strip())
        time.sleep(1)
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()  # New line after each lyric line
        time.sleep(1)


def print_lyrics():
    lyrics = []
    lyrics = read_lyrics('r.txt')

    delay = [0.1, 0.2, 0.3, 0.4, 0.5,0.3,0.8]
    print("Pal Pal: ")
    time.sleep(2)
    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            #print(i)
            time.sleep(delay[i % len(delay)])
        print()
        if i < len(delay):
            time.sleep(delay[i])
        else:
            time.sleep(0.5)
print_lyrics()

"""def main():
    print_lyrics()
"""

