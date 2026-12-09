# IT Helpdesk Ticketing System

Command-line helpdesk queue built in Python without external libraries.

## What it does
- Logs Standard and Priority tickets into separate fixed-size circular queues (capacity: 10 each)
- Resolves Priority tickets before Standard tickets
- Saves resolved tickets to `resolved_tickets.txt`

## Run it
```bash python helpdesk_queue.py ```bash

## Known limit
Waiting queues live in memory, so unresolved tickets clear when you exit.
