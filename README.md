# The World Today — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/qiyuequkanhai/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/qiyuequkanhai/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up the world news of Thursday
26 November 2026, rendered as a single 1024×1024 PNG.

## What the page shows

- **Lead story — Trade war, second act:** the Trump administration
  proposes new Section 301 tariffs on 14 trading partners, with a rate
  table (China 20%, rising to 40% if the trade truce lapses; India 25%,
  or 17% with a deal; Vietnam 35%, or 20%; EU, Japan and South Korea 15%).
- **New York:** the 100th Macy's Thanksgiving Day Parade is postponed
  to Saturday 28 November by a nor'easter — the first weather
  postponement in the parade's 100 years.
- **Ukraine:** Russian ballistic missiles hit Kyiv, wounding seven, and
  two grain ships are struck near Odesa.
- **Gaza:** nine Palestinians killed overnight, including Hamas-appointed
  deputy education minister Khaled Abu Nada, in a third straight night of
  strikes despite a year-old ceasefire.
- **North Korea:** Kim Jong Un vows to build more nuclear weapons after
  inspecting two nuclear-material plants.
- **Egypt:** a fuel tanker fire above a tunnel in Giza's Warraq district
  kills at least 31 people.
- **In brief:** a FedEx MD-11 overruns a runway at Miami airport; a U.S.
  court blocks a new birthright-citizenship order; India marks 18 years
  since the 26/11 Mumbai attacks.

Every headline, figure and date was checked against reporting from
Reuters, AP, CNN, Al Jazeera and the U.S. Trade Representative on
26 November 2026.

## How to run

```sh
# Rebuild the image (deterministic: identical bytes every run)
python3 tools/build_image.py

# Copy entry.png to the output directory
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` uses only the Python standard library and only copies the
repo's `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`.
`tools/build_image.py` renders the page with Pillow and the system DejaVu
fonts; it makes no network requests.
