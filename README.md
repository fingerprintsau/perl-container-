# Perl container, wrapped in Python

Perl only runs inside the container. The host just builds and starts it.

## Files
- `Dockerfile` — perl:5.38-slim, copies in `app.pl`, runs it as the only job
- `app.pl` — the Perl code, prints a hello, version and time
- `run.py` — Python wrapper, no Perl on the host

## Use it (on a PC with Docker Desktop)
```
python3 run.py build
python3 run.py run
python3 run.py run hello world
python3 run.py shell
```

## How it works
- `build` = `docker build -t perl-container:latest .`
- `run` = `docker run --rm perl-container:latest [args]`
- The container is removed after each run (`--rm`), so nothing stays behind.
- No antimalware / background services inside the container — just Perl.
