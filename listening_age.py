"""
Listening Age Calculator
------------------------
Takes a ranked list of songs (from an Apple Music Replay playlist) and
estimates a "listening age" based on when your favorite music came out.

Idea: people tend to bond most with music from their teen years. So each
song implies an age: how old you'd be today if you were a teenager when
that song was released.

    implied age = (current year - release year) + ANCHOR_AGE

Songs are combined with a RANK-WEIGHTED average, so your #1 song counts
the most and your last song counts the least.
"""

# ---------------------------------------------------------------
# SETTINGS (assumptions you can change and explain in the report)
# ---------------------------------------------------------------
CURRENT_YEAR = 2026   # the Replay year
ANCHOR_AGE = 16       # the age we assume people "bond" with music

# ---------------------------------------------------------------
# DATA: Replay 2026 top songs, in rank order (#1 first)
# Release years were entered manually and should be double-checked.
# ---------------------------------------------------------------
songs = [
    {"title": "Brokenhearted (feat. Wanya Morris)", "artist": "Brandy", "year": 1995},
    {"title": "Sittin' Up In My Room", "artist": "Brandy", "year": 1995},
    {"title": "Almost Doesn't Count", "artist": "Brandy", "year": 1998},
    {"title": "Try a Little Tenderness", "artist": "Otis Redding", "year": 1966},
    {"title": "Tell Me Something Good", "artist": "P!nk", "year": 2006},
    {"title": "Ben", "artist": "Michael Jackson", "year": 1972},
    {"title": "Not Gon' Cry", "artist": "Mary J. Blige", "year": 1996},
    {"title": "Total Praise (with Vision)", "artist": "Richard Smallwood", "year": 1996},
    {"title": "I Don't Love You Anymore", "artist": "Teddy Pendergrass", "year": 1979},
    {"title": "Do Right Woman, Do Right Man", "artist": "Aretha Franklin", "year": 1967},
    {"title": "The Girl's Alright With Me", "artist": "The Temptations", "year": 1964},
    {"title": "End of the Road", "artist": "Boyz II Men", "year": 1992},
    {"title": "Soon as I Get Home", "artist": "Faith Evans", "year": 1995},
    {"title": "Sweet Lady", "artist": "Tyrese", "year": 1998},
    {"title": "My Life", "artist": "Mary J. Blige", "year": 1994},
    {"title": "Here Comes the Pain Again", "artist": "Karyn White", "year": 1991},
    {"title": "The Whole Town's Laughing at Me", "artist": "Teddy Pendergrass", "year": 1977},
    {"title": "Get Ready", "artist": "The Temptations", "year": 1966},
    {"title": "(I Know) I'm Losing You", "artist": "The Temptations", "year": 1966},
    {"title": "On Bended Knee", "artist": "Boyz II Men", "year": 1994},
    {"title": "I Can Love You (feat. Lil' Kim)", "artist": "Mary J. Blige", "year": 1997},
    {"title": "Everything", "artist": "Mary J. Blige", "year": 1997},
]


def calculate_listening_age(song_list, current_year=CURRENT_YEAR, anchor_age=ANCHOR_AGE):
    """Return a dictionary of results for a ranked list of songs."""
    n = len(song_list)

    # Rank 1 gets weight n, rank 2 gets n-1, ... last song gets 1.
    weights = [n - i for i in range(n)]

    # Rank-weighted average release year
    weighted_sum = sum(w * s["year"] for w, s in zip(weights, song_list))
    weighted_avg_year = weighted_sum / sum(weights)

    # Plain (unweighted) average, kept for comparison in the report
    plain_avg_year = sum(s["year"] for s in song_list) / n

    # Convert average release year into a listening age
    listening_age = (current_year - weighted_avg_year) + anchor_age
    plain_listening_age = (current_year - plain_avg_year) + anchor_age

    oldest = min(song_list, key=lambda s: s["year"])
    newest = max(song_list, key=lambda s: s["year"])

    return {
        "n_songs": n,
        "weighted_avg_year": weighted_avg_year,
        "plain_avg_year": plain_avg_year,
        "listening_age": listening_age,
        "plain_listening_age": plain_listening_age,
        "oldest": oldest,
        "newest": newest,
    }


if __name__ == "__main__":
    r = calculate_listening_age(songs)

    print(f"Songs analyzed: {r['n_songs']}")
    print(f"Rank-weighted average release year: {r['weighted_avg_year']:.1f}")
    print(f"Plain average release year:         {r['plain_avg_year']:.1f}")
    print()
    print(f"YOUR LISTENING AGE (rank-weighted): {r['listening_age']:.0f}")
    print(f"(Unweighted version for comparison:  {r['plain_listening_age']:.0f})")
    print()
    print(f"Oldest song: {r['oldest']['title']} - {r['oldest']['artist']} ({r['oldest']['year']})")
    print(f"Newest song: {r['newest']['title']} - {r['newest']['artist']} ({r['newest']['year']})")
