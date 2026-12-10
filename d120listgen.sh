curl -sL "https://gist.github.com/atoponce/648436a7b8492d13039040e38f87762b/raw/007d154bccc7a32a355d96b87e643b90c4937857/dicekey-wordlist-14400.txt" | \
awk '{d1 = int((NR - 1) / 120) + 1; d2 = ((NR - 1) % 120) + 1; printf "%03d-%03d\t%s\n", d1, d2, $2}' > wordlist_2d120.txt
