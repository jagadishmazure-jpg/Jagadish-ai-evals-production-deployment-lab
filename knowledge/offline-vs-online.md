# Offline vs online evaluation

By Aventure Cloud

- **Offline** — no user is waiting. Datasets come from logs and history; metrics can be complex and thorough.
- **Online** — runs in real time as the model responds. Checks must be fast and lightweight: a harmful-content filter, a cheaper smaller model as judge, or simple heuristics. The user should not wait on a complex judge, except in specific high-risk scenarios.

Running an elaborate metric suite on every interaction is prohibitively expensive and adds noise, so deep checks usually run on a sample.
