"""Models for the Music Library System.

The Song class stores each song's own details while also maintaining
library-wide statistics that are shared by every song in the collection.
"""


class Song:
    """Represents a song and maintains statistics for the whole library.

    Instance attributes (name, artist, genre) describe a single song. The class
    attributes below are shared by every Song instance and are updated from
    __init__ each time a new song is created.
    """

    # Library-wide data. These live on the class (not on individual songs) so
    # that every new Song contributes to the same totals and collections.
    count = 0          # Total number of Song objects created.
    genres = []        # Unique genres found across all songs.
    artists = []       # Unique artists found across all songs.
    genre_count = {}   # Number of songs per genre, e.g. {"Rap": 5}.
    artist_count = {}  # Number of songs per artist, e.g. {"Beyonce": 17}.

    def __init__(self, name, artist, genre):
        """Save this song's details and update the shared library statistics."""
        self.name = name
        self.artist = artist
        self.genre = genre

        # Each helper updates one class-level statistic for this new song.
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total number of songs in the library."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Record a genre once, ignoring genres already in the library."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Record an artist once, ignoring artists already in the library."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment a genre's song count, creating the entry if necessary."""
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artist_count(cls, artist):
        """Increment an artist's song count, creating the entry if necessary."""
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1

    # The lab brief spells this method "add_to_artists_count". Keep an alias so
    # both names work without duplicating the counting logic above.
    @classmethod
    def add_to_artists_count(cls, artist):
        """Alias for add_to_artist_count (matches the lab brief's naming)."""
        cls.add_to_artist_count(artist)
