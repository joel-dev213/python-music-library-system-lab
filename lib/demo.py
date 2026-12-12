"""Run a small demo of the Music Library System.

Usage:
    cd lib
    python3 demo.py
"""

from song import Song


def main():
    """Create a few songs and print the statistics they generate."""
    Song("99 Problems", "Jay Z", "Rap")
    Song("Halo", "Beyonce", "Pop")
    Song("Smells Like Teen Spirit", "Nirvana", "Rock")
    Song("Sara Smile", "Hall and Oates", "Pop")

    print("Total songs:  ", Song.count)
    print("Genres:       ", Song.genres)
    print("Artists:      ", Song.artists)
    print("Genre counts: ", Song.genre_count)
    print("Artist counts:", Song.artist_count)


if __name__ == "__main__":
    main()
