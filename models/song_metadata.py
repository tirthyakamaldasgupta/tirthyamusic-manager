from typing import TypedDict


class SongMetadata(TypedDict):
    singer: str
    composer: str
    lyricist: str
    movie: str
    year: int
    label: str
