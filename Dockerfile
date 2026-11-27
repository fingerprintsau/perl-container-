# Perl container - lean, like a clean Ubuntu build
# Base: official Perl on Debian slim, no extra bloat
FROM perl:5.38-slim

# No apt bloat, no Defender, no background services - just Perl
WORKDIR /app

# Copy the Perl app in
COPY app.pl /app/app.pl

# Perl runs as the container's only job
CMD ["perl", "/app/app.pl"]
