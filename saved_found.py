#!/usr/bin/env python3
"""Search your own saved-post metadata locally. No scraping, no passwords."""
import argparse
import json
import sys


def load_posts(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("Expected a JSON list of saved posts")
    return data


def matches(post, query=None, creator=None, collection=None):
    if query:
        haystack = " ".join(
            str(post.get(k, "")) for k in ("title", "caption", "creator", "collection")
        ).lower()
        if query.lower() not in haystack:
            return False
    if creator and creator.lower() not in str(post.get("creator", "")).lower():
        return False
    if collection and collection.lower() not in str(post.get("collection", "")).lower():
        return False
    return True


def search(posts, query=None, creator=None, collection=None):
    return [p for p in posts if matches(p, query, creator, collection)]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Search your saved posts locally")
    parser.add_argument("file", help="JSON file with your saved-post metadata")
    parser.add_argument("--query", help="Keyword to search in title/caption/creator/collection")
    parser.add_argument("--creator", help="Filter by creator")
    parser.add_argument("--collection", help="Filter by collection")
    args = parser.parse_args(argv)

    try:
        posts = load_posts(args.file)
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f"Could not read {args.file}: {e}", file=sys.stderr)
        return 1

    results = search(posts, args.query, args.creator, args.collection)
    if not results:
        print("No matches found.")
        return 0
    for post in results:
        print(f"- {post.get('title', 'Untitled')} by @{post.get('creator', 'unknown')}")
        if post.get("collection"):
            print(f"  Collection: {post['collection']}")
        if post.get("url"):
            print(f"  {post['url']}")
    print(f"\n{len(results)} match(es) found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
