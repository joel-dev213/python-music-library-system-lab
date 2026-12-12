# Python Music Library System

A small object-oriented Python project that models songs and keeps track of
library-wide statistics such as the total song count, unique artists and
genres, and how many songs belong to each artist and genre.

![Terminal showing the Music Library System demo and test suite passing](docs/screenshot.png)

## Description

The `Song` class stores a song's `name`, `artist`, and `genre`. It also uses
**class attributes** and **class methods** to maintain shared statistics for
every song that is created. This makes the class useful for features such as
music recommendations, reporting, and library analytics.

When a new `Song` is instantiated, the class automatically:

- Increments the total song count.
- Adds the song's genre and artist to the library's unique lists.
- Updates the number of songs for that genre and artist.

## Features

- Create a song with a name, artist, and genre.
- Track the total number of songs in the library.
- Keep a unique list of all genres and artists.
- Count how many songs belong to each genre.
- Count how many songs belong to each artist.
- Update all statistics automatically through dedicated class methods.

## Project Structure

```text
python-music-library-system-lab/
├── docs/
│   └── screenshot.png       # Demo and test-run screenshot used in this README
├── lib/
│   ├── demo.py              # Runnable example that prints library statistics
│   ├── song.py              # Song class and library statistics
│   └── testing/
│       ├── conftest.py      # Pytest output formatting
│       └── song_test.py     # Unit tests for the Song class
├── .gitignore
├── Pipfile
├── Pipfile.lock
├── pytest.ini
├── CONTRIBUTING.md
├── LICENSE.md
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.8 or newer
- `pip` (or [Pipenv](https://pipenv.pypa.io/) if you prefer to use the included
  `Pipfile`)

### Installation

Clone the repository and install the test dependency:

```bash
git clone https://github.com/joel-dev213/python-music-library-system-lab.git
cd python-music-library-system-lab
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

Alternatively, install the project dependencies with Pipenv:

```bash
pipenv install
pipenv shell
```

## Usage

To see the class in action, run the included demo from the `lib` directory:

```bash
cd lib
python3 demo.py
```

The `Song` class lives in `lib/song.py`, so run your own scripts from the
`lib` directory or add `lib` to `PYTHONPATH`.

```python
from song import Song

Song("99 Problems", "Jay Z", "Rap")
Song("Halo", "Beyonce", "Pop")
Song("Smells Like Teen Spirit", "Nirvana", "Rock")
Song("Sara Smile", "Hall and Oates", "Pop")

print(Song.count)
# 4

print(Song.genres)
# ['Rap', 'Pop', 'Rock']

print(Song.artists)
# ['Jay Z', 'Beyonce', 'Nirvana', 'Hall and Oates']

print(Song.genre_count)
# {'Rap': 1, 'Pop': 2, 'Rock': 1}

print(Song.artist_count)
# {'Jay Z': 1, 'Beyonce': 1, 'Nirvana': 1, 'Hall and Oates': 1}
```

## Class Reference

### Instance attributes

| Attribute | Description |
| --- | --- |
| `name` | The title of the song. |
| `artist` | The artist or band that performed the song. |
| `genre` | The musical genre of the song. |

### Class attributes

| Attribute | Description |
| --- | --- |
| `count` | Total number of `Song` objects created. |
| `genres` | Unique genres found across all songs. |
| `artists` | Unique artists found across all songs. |
| `genre_count` | Number of songs per genre. |
| `artist_count` | Number of songs per artist. |

### Class methods

| Method | Description |
| --- | --- |
| `add_song_to_count()` | Increments `count` by one. |
| `add_to_genres(genre)` | Adds a genre to `genres` if it is new. |
| `add_to_artists(artist)` | Adds an artist to `artists` if they are new. |
| `add_to_genre_count(genre)` | Increments or creates the count for a genre. |
| `add_to_artist_count(artist)` | Increments or creates the count for an artist. |
| `add_to_artists_count(artist)` | Alias for `add_to_artist_count`, matching the lab brief. |

## Running the Tests

Run the test suite from the project root:

```bash
python3 -m pytest
```

Expected result:

```text
......                                                                   [100%]
6 passed
```

## Contributing

Contributions, bug reports, and suggestions are welcome. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/my-change`.
3. Commit your changes with a descriptive message.
4. Push the branch and open a pull request.

## License

This project is educational content distributed under the
[Learn.co Educational Content License](LICENSE.md).
