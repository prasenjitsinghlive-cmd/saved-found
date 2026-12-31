import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from saved_found import search

POSTS = [
    {"title": "Winter in Kashmir", "caption": "Snowfall", "creator": "koffeeluvrr", "collection": "Travel"},
    {"title": "Coffee", "caption": "Morning", "creator": "someone", "collection": "Coffee"},
]


def test_query_search():
    assert len(search(POSTS, query="kashmir")) == 1


def test_creator_filter():
    assert len(search(POSTS, creator="koffeeluvrr")) == 1


def test_no_match():
    assert search(POSTS, query="desert") == []
