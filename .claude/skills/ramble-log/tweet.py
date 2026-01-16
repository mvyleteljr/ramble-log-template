#!/usr/bin/env python3
"""
X (Twitter) integration for ramble-log.
Simple posting via the X API v2 free tier.

Usage:
    uv run tweet.py "This is my tweet"
    uv run tweet.py "Multi-line tweet
    with line breaks"

Setup:
    1. Go to https://developer.x.com and sign up for a developer account
    2. Create a new project/app with Read and Write permissions
    3. Generate API Key, API Secret, Access Token, and Access Token Secret
    4. Create x_credentials.json in this directory:
       {
           "api_key": "your-api-key",
           "api_secret": "your-api-secret",
           "access_token": "your-access-token",
           "access_token_secret": "your-access-token-secret"
       }

Free tier limits:
    - 1,500 tweets/month
    - 17 tweets per 24 hours
"""

import json
import sys
from pathlib import Path

try:
    import tweepy
except ImportError:
    print("Error: tweepy not installed. Run: uv add tweepy")
    sys.exit(1)


def load_credentials():
    """Load X API credentials from x_credentials.json."""
    creds_path = Path(__file__).parent / "x_credentials.json"

    if not creds_path.exists():
        print(f"Error: {creds_path} not found.")
        print("Create it with your X API credentials. See script header for format.")
        sys.exit(1)

    with open(creds_path) as f:
        return json.load(f)


def post_tweet(text: str) -> dict:
    """Post a tweet and return the response."""
    creds = load_credentials()

    client = tweepy.Client(
        consumer_key=creds["api_key"],
        consumer_secret=creds["api_secret"],
        access_token=creds["access_token"],
        access_token_secret=creds["access_token_secret"],
    )

    response = client.create_tweet(text=text)
    return response


def main():
    if len(sys.argv) < 2:
        print("Usage: uv run tweet.py \"Your tweet text\"")
        sys.exit(1)

    text = sys.argv[1]

    if len(text) > 280:
        print(f"Error: Tweet is {len(text)} characters (max 280)")
        sys.exit(1)

    try:
        response = post_tweet(text)
        tweet_id = response.data["id"]
        print(f"Posted: https://x.com/i/status/{tweet_id}")
    except tweepy.TweepyException as e:
        print(f"Error posting tweet: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
