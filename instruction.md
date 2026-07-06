Parse the Apache-style access log at `/app/access.log` and produce a JSON
summary report at `/app/report.json`.

The report must be a JSON object with exactly these keys:

1. `total_requests` — integer, the total number of requests in the log.
2. `unique_ips` — integer, the count of distinct client IP addresses.
3. `top_path` — string, the request path that appears most often.

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` matches the actual number of log entries.
3. `unique_ips` matches the actual number of distinct source IPs.
4. `top_path` is the path with the highest request count.
