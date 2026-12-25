FROM debian:bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends fortune-mod fortunes-min cowsay netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# fortune and cowsay are installed in /usr/games
ENV PATH="/usr/games:${PATH}"

WORKDIR /app
COPY wisecow.sh .
RUN chmod +x wisecow.sh && chown 1000:1000 /app

USER 1000
EXPOSE 4499
CMD ["./wisecow.sh"]
