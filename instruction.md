Analyze the Apache-style access log at `/app/access.log` and write the summary to
`/app/report.json`.

Success criteria:

1. `/app/report.json` is valid JSON containing exactly the top-level keys
   `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty request lines in
   the log.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses
   in the log.
4. `top_path` is the string path requested most often. If paths are tied, use the
   path whose first request appears earliest in the log.
