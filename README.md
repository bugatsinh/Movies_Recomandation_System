# Movie Recommendation System

A simple command-line application for managing and rating your movie collection.

## Overview

This Movie Manager system allows users to maintain a personal movie database with ratings, watch status, and genre information. All movie data is stored in a JSON file for persistent storage.

## Features

- **Add Movie**: Add new movies to your collection with a name and genre
- **View Movies**: Display all movies in your database with their details
- **Search Movie**: Find a specific movie by name
- **Rate Movie**: Assign a rating (0-10) to movies you've watched
- **Mark as Watched**: Track which movies you've already watched
- **Top Rated Movies**: View movies sorted by their ratings

## How It Works

### Data Structure

Each movie is stored as a dictionary with:
- `movie_name`: Title of the movie
- `movie_category`: Genre classification
- `rating`: User rating (0-10, default is 0)
- `watched`: Status - 'yes' or 'no'

### Core Functionality

1. **Add Movie** - Creates a new movie entry and stores it in `movies.json`
2. **View All** - Lists all movies with their complete information
3. **Search** - Finds and displays a specific movie by name
4. **Rate** - Updates a movie's rating (capped at maximum 10)
5. **Watch Status** - Marks movies as watched/unwatched
6. **Top Rated** - Displays highest-rated movies in descending order

## Storage

All data is persisted in a `movies.json` file that's automatically created and updated with each operation.

## Usage

Run the program and select from the menu options:
```
========== Movie Manager ==========
    1. Add Movie
    2. View Movies
    3. Watch Movie
    4. Rate Movie
    5. Search Movie
    6. Show Top Rated Movies
    7. Exit
```