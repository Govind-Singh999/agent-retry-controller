# Agent Retry Controller

Bounded exponential retry planner with idempotency checks and error classification.

## Quick start

Python 3.10+; no third-party runtime dependencies. From this directory:

```sh
python app.py
python -m unittest discover -v
```

The optional positional argument is a JSON file matching `example.json`. Output is JSON on stdout.

## Scope & limitations

Plans retries; never sleeps or executes arbitrary actions.

## Sample input

```json
{
  "idempotent": true,
  "events": [
    "timeout",
    "transient",
    "success"
  ]
}
```

## License

MIT. See LICENSE.


## Project ownership

Govind Singh Kushwah — GOVIND AI LABS. Early-stage independent reference implementation; AI-assisted development.
