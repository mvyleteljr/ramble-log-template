#!/usr/bin/env python3
"""
Google Calendar integration for ramble-log.
Focuses on creating events. Reading is secondary.

Usage:
    # Basic event
    uv run gcal.py create "Coffee chat" "2025-01-15 14:00" "1h"

    # With attendees (sends invites)
    uv run gcal.py create "Sync with team" "tomorrow 2pm" "1h" --attendees "alice@example.com,bob@example.com"

    # With Google Meet link
    uv run gcal.py create "Video call" "tomorrow 3pm" "30m" --meet

    # With description, location, attendees, and meet
    uv run gcal.py create "Project kickoff" "2025-01-20 10:00" "2h" \
        --description "Discuss roadmap" \
        --location "101 Spring Street" \
        --attendees "collaborator@example.com" \
        --meet

    # All-day event
    uv run gcal.py create "Deadline: Application" "2025-01-25" --allday

    # With reminder (minutes before)
    uv run gcal.py create "Important call" "tomorrow 4pm" "30m" --remind 30

    # Recurring event
    uv run gcal.py create "Weekly review" "monday 9am" "1h" --repeat weekly

    # List and free/busy
    uv run gcal.py list --days 7
    uv run gcal.py free "2025-01-15"

Setup:
    1. Go to https://console.cloud.google.com/
    2. Create a project (or select existing)
    3. Enable the Google Calendar API
    4. Go to Credentials → Create Credentials → OAuth client ID
    5. Application type: Desktop app
    6. Download JSON and save as credentials.json in this directory
    7. Run any command — it will open browser for OAuth consent
"""

import argparse
import datetime
import os
import pickle
import sys
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dateutil import parser as date_parser
from dateutil.relativedelta import relativedelta

# If modifying scopes, delete token.pickle
SCOPES = ['https://www.googleapis.com/auth/calendar']

# Paths - credentials live in the skill directory
SKILL_DIR = Path(__file__).parent
CREDENTIALS_FILE = SKILL_DIR / 'credentials.json'
TOKEN_FILE = SKILL_DIR / 'token.pickle'


def get_calendar_service():
    """Authenticate and return the Calendar API service."""
    creds = None

    # Load existing token
    if TOKEN_FILE.exists():
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)

    # Refresh or get new credentials
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                print(f"ERROR: No credentials.json found at {CREDENTIALS_FILE}")
                print("\nSetup instructions:")
                print("1. Go to https://console.cloud.google.com/")
                print("2. Create a project (or select existing)")
                print("3. Enable the Google Calendar API")
                print("4. Go to Credentials → Create Credentials → OAuth client ID")
                print("5. Application type: Desktop app")
                print("6. Download JSON and save as credentials.json in:")
                print(f"   {SKILL_DIR}")
                sys.exit(1)

            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token for next run
        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(creds, token)

    return build('calendar', 'v3', credentials=creds)


def parse_duration(duration_str: str) -> datetime.timedelta:
    """Parse duration string like '1h', '30m', '1h30m', '2h'."""
    duration_str = duration_str.lower().strip()
    hours = 0
    minutes = 0

    if 'h' in duration_str:
        parts = duration_str.split('h')
        hours = int(parts[0])
        if len(parts) > 1 and parts[1]:
            minutes = int(parts[1].replace('m', ''))
    elif 'm' in duration_str:
        minutes = int(duration_str.replace('m', ''))
    else:
        # Assume hours if just a number
        hours = int(duration_str)

    return datetime.timedelta(hours=hours, minutes=minutes)


def parse_datetime(dt_str: str) -> datetime.datetime:
    """Parse flexible datetime string."""
    dt_str = dt_str.lower().strip()
    now = datetime.datetime.now()

    # Handle relative dates
    if dt_str == 'today':
        return now.replace(hour=9, minute=0, second=0, microsecond=0)
    elif dt_str == 'tomorrow':
        return (now + datetime.timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)
    elif dt_str.startswith('tomorrow '):
        base = now + datetime.timedelta(days=1)
        time_part = dt_str.replace('tomorrow ', '')
        parsed_time = date_parser.parse(time_part)
        return base.replace(hour=parsed_time.hour, minute=parsed_time.minute, second=0, microsecond=0)

    # Use dateutil for everything else
    return date_parser.parse(dt_str)


def create_event(
    summary: str,
    start_str: str,
    duration_str: str = '1h',
    description: str = None,
    location: str = None,
    attendees: list = None,
    add_meet: bool = False,
    all_day: bool = False,
    reminder_minutes: int = None,
    repeat: str = None,
) -> dict:
    """Create a calendar event with full features."""
    service = get_calendar_service()

    start_dt = parse_datetime(start_str)
    timezone = 'America/New_York'  # TODO: make configurable

    if all_day:
        # All-day events use date, not dateTime
        event = {
            'summary': summary,
            'start': {'date': start_dt.strftime('%Y-%m-%d')},
            'end': {'date': (start_dt + datetime.timedelta(days=1)).strftime('%Y-%m-%d')},
        }
    else:
        duration = parse_duration(duration_str)
        end_dt = start_dt + duration
        event = {
            'summary': summary,
            'start': {'dateTime': start_dt.isoformat(), 'timeZone': timezone},
            'end': {'dateTime': end_dt.isoformat(), 'timeZone': timezone},
        }

    # Optional fields
    if description:
        event['description'] = description
    if location:
        event['location'] = location

    # Attendees (sends invites automatically)
    if attendees:
        event['attendees'] = [{'email': email.strip()} for email in attendees]

    # Google Meet link
    if add_meet:
        event['conferenceData'] = {
            'createRequest': {
                'requestId': f"meet-{datetime.datetime.now().timestamp()}",
                'conferenceSolutionKey': {'type': 'hangoutsMeet'},
            }
        }

    # Custom reminder
    if reminder_minutes is not None:
        event['reminders'] = {
            'useDefault': False,
            'overrides': [{'method': 'popup', 'minutes': reminder_minutes}],
        }

    # Recurrence
    if repeat:
        freq_map = {
            'daily': 'DAILY',
            'weekly': 'WEEKLY',
            'monthly': 'MONTHLY',
            'yearly': 'YEARLY',
        }
        if repeat.lower() in freq_map:
            event['recurrence'] = [f"RRULE:FREQ={freq_map[repeat.lower()]}"]

    # Create the event
    created = service.events().insert(
        calendarId='primary',
        body=event,
        conferenceDataVersion=1 if add_meet else 0,
        sendUpdates='all' if attendees else 'none',
    ).execute()

    # Output
    print(f"Created: {summary}")
    if all_day:
        print(f"  When: {start_dt.strftime('%a %b %d')} (all day)")
    else:
        print(f"  When: {start_dt.strftime('%a %b %d, %I:%M %p')} - {end_dt.strftime('%I:%M %p')}")

    if attendees:
        print(f"  Invites sent to: {', '.join(attendees)}")

    if add_meet and 'conferenceData' in created:
        meet_link = created['conferenceData'].get('entryPoints', [{}])[0].get('uri', '')
        if meet_link:
            print(f"  Meet: {meet_link}")

    if repeat:
        print(f"  Repeats: {repeat}")

    print(f"  Link: {created.get('htmlLink')}")

    return created


def list_events(days: int = 7, max_results: int = 10) -> list:
    """List upcoming events."""
    service = get_calendar_service()

    now = datetime.datetime.utcnow().isoformat() + 'Z'
    end = (datetime.datetime.utcnow() + datetime.timedelta(days=days)).isoformat() + 'Z'

    events_result = service.events().list(
        calendarId='primary',
        timeMin=now,
        timeMax=end,
        maxResults=max_results,
        singleEvents=True,
        orderBy='startTime'
    ).execute()

    events = events_result.get('items', [])

    if not events:
        print('No upcoming events.')
        return []

    print(f"Upcoming events (next {days} days):\n")
    for event in events:
        start = event['start'].get('dateTime', event['start'].get('date'))
        try:
            start_dt = date_parser.parse(start)
            time_str = start_dt.strftime('%a %b %d, %I:%M %p')
        except:
            time_str = start
        print(f"  • {time_str}: {event['summary']}")

    return events


def check_free_busy(date_str: str) -> dict:
    """Check free/busy status for a given day."""
    service = get_calendar_service()

    date = parse_datetime(date_str).date()
    start = datetime.datetime.combine(date, datetime.time.min).isoformat() + 'Z'
    end = datetime.datetime.combine(date, datetime.time.max).isoformat() + 'Z'

    body = {
        'timeMin': start,
        'timeMax': end,
        'items': [{'id': 'primary'}]
    }

    result = service.freebusy().query(body=body).execute()
    busy = result['calendars']['primary']['busy']

    print(f"Busy times on {date.strftime('%a %b %d')}:\n")
    if not busy:
        print("  No busy blocks - day is free!")
    else:
        for block in busy:
            start_dt = date_parser.parse(block['start'])
            end_dt = date_parser.parse(block['end'])
            print(f"  • {start_dt.strftime('%I:%M %p')} - {end_dt.strftime('%I:%M %p')}")

    return busy


def main():
    parser = argparse.ArgumentParser(description='Google Calendar CLI for ramble-log')
    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Create event
    create_parser = subparsers.add_parser('create', help='Create an event')
    create_parser.add_argument('summary', help='Event title')
    create_parser.add_argument('start', help='Start time (e.g., "2025-01-15 14:00", "tomorrow 9am")')
    create_parser.add_argument('duration', nargs='?', default='1h', help='Duration (e.g., "1h", "30m", "1h30m")')
    create_parser.add_argument('--description', '-d', help='Event description')
    create_parser.add_argument('--location', '-l', help='Event location')
    create_parser.add_argument('--attendees', '-a', help='Comma-separated emails to invite')
    create_parser.add_argument('--meet', '-m', action='store_true', help='Add Google Meet link')
    create_parser.add_argument('--allday', action='store_true', help='Create all-day event')
    create_parser.add_argument('--remind', type=int, help='Reminder N minutes before')
    create_parser.add_argument('--repeat', choices=['daily', 'weekly', 'monthly', 'yearly'], help='Recurrence')

    # List events
    list_parser = subparsers.add_parser('list', help='List upcoming events')
    list_parser.add_argument('--days', type=int, default=7, help='Number of days to look ahead')
    list_parser.add_argument('--max', type=int, default=10, help='Max number of events')

    # Free/busy
    free_parser = subparsers.add_parser('free', help='Check free/busy for a day')
    free_parser.add_argument('date', help='Date to check (e.g., "2025-01-15", "tomorrow")')

    args = parser.parse_args()

    if args.command == 'create':
        attendees = args.attendees.split(',') if args.attendees else None
        create_event(
            summary=args.summary,
            start_str=args.start,
            duration_str=args.duration,
            description=args.description,
            location=args.location,
            attendees=attendees,
            add_meet=args.meet,
            all_day=args.allday,
            reminder_minutes=args.remind,
            repeat=args.repeat,
        )
    elif args.command == 'list':
        list_events(args.days, args.max)
    elif args.command == 'free':
        check_free_busy(args.date)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
