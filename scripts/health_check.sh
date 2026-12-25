#!/usr/bin/env bash
# Checks whether an application is up, based on its HTTP status code.
# Usage: ./health_check.sh <url> [log_file]

url="$1"
log_file="${2:-health.log}"

if [ -z "$url" ]; then
    echo "Usage: $0 <url> [log_file]"
    exit 2
fi

# curl prints 000 when it cannot connect at all
code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 10 "$url")

if [[ "$code" =~ ^[23] ]]; then
    status="UP"
    result=0
else
    status="DOWN"
    result=1
fi

echo "$(date '+%Y-%m-%d %H:%M:%S') $url $status (HTTP $code)" | tee -a "$log_file"
exit $result
