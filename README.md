# One Line to Your Past Self Before That Trade
[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/khaliefk/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/khaliefk/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

See the bounty page at https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.

Entry for the make.fun bounty `u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`.

The entry is one line:

> Don't click Swap, it's you from 18 minutes later: that 'LP burnt, dev doxxed' coin you ape your last $800 into at 1:13 a.m. rugs at 1:31, and you'll still be awake at dawn calling its dead chart 'just a dip'.

The warning lands at the click. Future self proves the message is real by naming the rug minute, repeats the two lies printed on the buy screen, and puts a price on the night that follows. 208 characters, one line, no explanation after it.

## Run it

```
python3 main.py
```

The program writes the line to `/output/entry.txt`. On a machine where that path cannot be created, it falls back to `./entry.txt` in the working directory. Before writing, it checks the line holds 1 to 280 characters, carries no newline, and has no stray whitespace. After writing, it reads the file back and compares it byte for byte with the line in the code.

Output looks like this:

```
Don't click Swap, it's you from 18 minutes later: that 'LP burnt, dev doxxed' coin you ape your last $800 into at 1:13 a.m. rugs at 1:31, and you'll still be awake at dawn calling its dead chart 'just a dip'. (208 chars) -> /output/entry.txt
```

## Files

- `main.py` holds the line and the write logic. Python standard library only.
- `LICENSE` is MIT.
