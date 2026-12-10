# BUS 310 · City rideshare revenue

**Houston collected $183,343 from completed trips.** Houston completed more trips than Los Angeles and earned more per trip than New York. This dashboard asks city operations managers where to test trip-volume or trip-mix initiatives.

## Open the presentation

[Download the self-contained dashboard](https://github.com/euntaec123/bju-bus-310-template-repo/raw/refs/heads/presentation-dashboard/data/dashboard.html) and open the downloaded HTML file in a browser. All charts and evidence panels work offline. The source links require internet access.

To use Streamlit from this branch:

```sh
pip install -r requirements.txt
streamlit run app.py
```

## Present in 3–5 minutes

1. Open with Houston’s total and point to the city rankings.
2. Compare Houston with LA on volume and with New York on revenue per trip.
3. Explain the 60-day pilots, their comparison zones, and the need for cost data.
4. For a longer visit, expand the trip-length evidence. Use the other expandable panels for questions on the gap calculation, uncertainty, or data quality.

## Data and attribution

This is a presentation adaptation of Connor Hairgrove’s [BUS 310 source analysis](https://github.com/connorace67/bju-bus-310-template-repo/blob/0f3a8acf24e1c88f407f1a613cd73f7bd83ac327/README.md), using the [saved aggregate results](https://github.com/connorace67/bju-bus-310-template-repo/blob/0f3a8acf24e1c88f407f1a613cd73f7bd83ac327/data/results.json) and [verification report](https://github.com/connorace67/bju-bus-310-template-repo/blob/0f3a8acf24e1c88f407f1a613cd73f7bd83ac327/data/verification.md). The board uses a fixed snapshot of those results. The source contains the SQL, statistical methods, and diagnostics.

The revenue comparison covers 16,827 completed trips from January 2022 through June 2024, grouped by pickup city. Failed and refunded payments contribute zero dollars. OpenAI Codex helped prepare the revised layout, presentation text, and dashboard code for Euntaec Hong. This adaptation does not claim authorship of the underlying analysis.
