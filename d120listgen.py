import urllib.request

url = "https://gist.github.com/atoponce/648436a7b8492d13039040e38f87762b/raw/007d154bccc7a32a355d96b87e643b90c4937857/dicekey-wordlist-14400.txt"
response = urllib.request.urlopen(url)
lines = response.read().decode("utf-8").splitlines()

if len(lines) != 14400:
    raise ValueError(f"Expected 14400 lines, got {len(lines)}")

with open("wordlist_2d120.txt", "w", encoding="utf-8") as out:
    for idx, line in enumerate(lines):
        word = line.split()[1]
        d1 = (idx // 120) + 1
        d2 = (idx % 120) + 1
        out.write(f"{d1:03d}-{d2:03d}\t{word}\n")
