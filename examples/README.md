# Rupy Examples

This directory contains example applications demonstrating various features of Rupy.

## Examples

### 1. Basic App (`basic_app.py`)
A simple application demonstrating basic GET and POST routes.

**Run:**
```bash
python examples/basic_app.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/hello
curl -X POST -d 'test data' http://127.0.0.1:8000/echo
```

### 2. REST API (`rest_api.py`)
A complete RESTful API example with all HTTP methods (GET, POST, PUT, PATCH, DELETE).

**Run:**
```bash
python examples/rest_api.py
```

**Test:**
```bash
# List items
curl http://127.0.0.1:8000/items

# Get item
curl http://127.0.0.1:8000/items/1

# Create item
curl -X POST -d '{"name": "New Item"}' http://127.0.0.1:8000/items

# Update item
curl -X PUT -d '{"name": "Updated"}' http://127.0.0.1:8000/items/1

# Patch item
curl -X PATCH -d '{"status": "inactive"}' http://127.0.0.1:8000/items/1

# Delete item
curl -X DELETE http://127.0.0.1:8000/items/1
```

### 3. Dynamic Routes (`dynamic_routes.py`)
Demonstrates dynamic path parameters.

**Run:**
```bash
python examples/dynamic_routes.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/user/alice
curl http://127.0.0.1:8000/blog/john/my-first-post
curl http://127.0.0.1:8000/products/electronics/laptop
```

### 4. All HTTP Methods (`all_methods.py`)
Comprehensive example showing all supported HTTP methods.

**Run:**
```bash
python examples/all_methods.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/resource                      # GET
curl -X POST -d 'data' http://127.0.0.1:8000/resource    # POST
curl -X PUT -d 'data' http://127.0.0.1:8000/resource/1   # PUT
curl -X PATCH -d 'data' http://127.0.0.1:8000/resource/1 # PATCH
curl -X DELETE http://127.0.0.1:8000/resource/1          # DELETE
curl -I http://127.0.0.1:8000/resource                   # HEAD
curl -X OPTIONS http://127.0.0.1:8000/resource           # OPTIONS
```

### 5. Method Decorators (`method_decorators.py`)
Uses the concise method-specific decorators (`@app.get`, `@app.post`, etc.) instead of `@app.route` with a `methods` parameter.

**Run:**
```bash
python examples/method_decorators.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/resource                      # GET
curl -X POST -d 'data' http://127.0.0.1:8000/resource    # POST
curl -X PUT -d 'data' http://127.0.0.1:8000/resource/1   # PUT
curl -X PATCH -d 'data' http://127.0.0.1:8000/resource/1 # PATCH
curl -X DELETE http://127.0.0.1:8000/resource/1          # DELETE
curl http://127.0.0.1:8000/user/alice
```

### 6. Telemetry Example (`telemetry_example.py`)
Demonstrates OpenTelemetry integration for metrics, tracing, and logging.

**Run:**
```bash
python examples/telemetry_example.py
```

### 7. CORS Middleware (`cors_middleware.py`)
Example demonstrating Cross-Origin Resource Sharing (CORS) middleware.

**Features:**
- Middleware execution demonstration
- OPTIONS preflight request handling
- Request logging

**Run:**
```bash
python examples/cors_middleware.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/api/data
curl -X OPTIONS http://127.0.0.1:8000/api/data
curl -X POST -d '{"test": "data"}' http://127.0.0.1:8000/api/data
```

### 8. JWT Authentication Middleware (`jwt_middleware.py`)
Example demonstrating JWT-based authentication middleware.

**Features:**
- Public vs protected routes
- Early response for unauthorized access
- Simulated token validation

**Run:**
```bash
python examples/jwt_middleware.py
```

**Test:**
```bash
# Public endpoints (no auth)
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/public
curl -X POST http://127.0.0.1:8000/login

# Protected endpoints (returns 401)
curl http://127.0.0.1:8000/protected/data
curl http://127.0.0.1:8000/protected/profile
```

### 9. Headers Example (`headers_example.py`)
Example demonstrating HTTP headers access in requests and responses.

**Features:**
- Access request headers like a dictionary
- Set custom response headers
- User-Agent automatic logging
- Middleware with header access

**Run:**
```bash
python examples/headers_example.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/headers
curl http://127.0.0.1:8000/echo-agent
curl -H 'User-Agent: MyBot/1.0' http://127.0.0.1:8000/
```

### 10. OpenAPI Endpoint (`openapi_example.py`)
Enables an OpenAPI/Swagger JSON endpoint and documents a small user API.

**Run:**
```bash
python examples/openapi_example.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/openapi.json
curl http://127.0.0.1:8000/api/users
curl http://127.0.0.1:8000/api/health
```

### 11. File Uploads (`upload_example.py`)
Serves an HTML upload form and demonstrates the `@app.upload` decorator with MIME type filtering and size limits. Files are streamed to disk.

**Run:**
```bash
python examples/upload_example.py
```

**Test:**
Open `http://127.0.0.1:8000/` in a browser, or upload with curl:
```bash
curl -F 'files=@some-file.png' http://127.0.0.1:8000/upload
```

### 12. Static Files (`static_files_example.py`)
Serves static files from a temporary directory with directory traversal protection. Runs on port **8009**.

**Run:**
```bash
python examples/static_files_example.py
```

**Test:**
```bash
curl http://127.0.0.1:8009/
curl http://127.0.0.1:8009/static/index.html
curl http://127.0.0.1:8009/static/style.css
```

### 13. Static Files from Project Directory (`static_files_example_2.py`)
Same as the static files example, but serves the `examples/static` directory from the script location. Runs on port **8010**.

**Run:**
```bash
python examples/static_files_example_2.py
```

**Test:**
```bash
curl http://127.0.0.1:8010/
curl http://127.0.0.1:8010/static/css/styles.css
```

### 14. Handlebars Templates (`template_example.py`)
Renders Handlebars templates with the `@app.template` decorator. Run from the repository root so the `template/` directory is found.

**Run:**
```bash
python examples/template_example.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/user/alice
```

See [TEMPLATE_DOCUMENTATION.md](../TEMPLATE_DOCUMENTATION.md) for the full template guide.

### 15. Template Class and Multiple Directories (`template_class_example.py`)
Demonstrates the `Template` class for programmatic rendering and template lookup across multiple directories with fallback.

**Run:**
```bash
python examples/template_class_example.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/generate-email
curl http://127.0.0.1:8000/generate-report
curl http://127.0.0.1:8000/template-info
```

### 16. Reverse Proxy (`reverse_proxy_example.py`)
Starts a small backend service on port **8001** and proxies `/api/*` to it with the `@app.proxy` decorator, forwarding headers and request bodies.

**Run:**
```bash
python examples/reverse_proxy_example.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/api/
curl http://127.0.0.1:8000/api/users
curl -X POST -d '{"name": "Charlie"}' http://127.0.0.1:8000/api/users
curl http://127.0.0.1:8000/api/data/123
```

### 17. Cookies and Auth Tokens (`cookies_auth_example.py`)
Demonstrates setting, reading, and deleting cookies, plus Bearer token authentication via `request.auth_token`.

**Run:**
```bash
python examples/cookies_auth_example.py
```

**Test:**
```bash
curl -c cookies.txt -X POST http://127.0.0.1:8000/login
curl -b cookies.txt http://127.0.0.1:8000/profile
curl -X POST -H 'Authorization: Bearer my-token' http://127.0.0.1:8000/preferences
curl -b cookies.txt -X POST http://127.0.0.1:8000/logout
```

### 18. Query Strings (`query_string_example.py`)
Demonstrates query string helpers: `get_query_param`, `query_params`, `get_query_keys`, and `get_path_without_query`.

**Run:**
```bash
python examples/query_string_example.py
```

**Test:**
```bash
curl 'http://127.0.0.1:8000/info?name=Ada&age=36&city=London'
curl 'http://127.0.0.1:8000/search?q=python&page=2&limit=20'
curl 'http://127.0.0.1:8000/keys?a=1&b=2'
```

### 19. Rate Limiting Middleware (`rate_limiting_middleware.py`)
Production-style rate limiting by IP address and User-Agent with a sliding window, multiple tiers, whitelists, and `X-RateLimit-*` response headers.

**Run:**
```bash
python examples/rate_limiting_middleware.py
```

**Test:**
```bash
curl -i http://127.0.0.1:8000/api/data          # inspect X-RateLimit-* headers
for i in $(seq 1 30); do curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8000/api/data; done
curl http://127.0.0.1:8000/stats
```

### 20. Combined Middlewares (`combined_middlewares.py`)
Combines logging, authentication, and rate-limiting middlewares and shows their execution order across routes.

**Run:**
```bash
python examples/combined_middlewares.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/public
curl http://127.0.0.1:8000/admin/dashboard
```

See [MIDDLEWARE_README.md](MIDDLEWARE_README.md) for the full middleware guide.

### 21. Geo-Blocking Middleware (`geo_blocking_middleware.py`)
Blocks or allows requests by country using MaxMind GeoLite2 data. Requires extra setup:

```bash
pip install geoip2
```

Download a GeoLite2 Country database and point the example at it (see the comments in the script).

**Run:**
```bash
python examples/geo_blocking_middleware.py
```

**Test:**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/country-info
```

## Notes

- Most examples run on `http://127.0.0.1:8000` by default; the static files examples use ports **8009** and **8010**, and the reverse proxy example also starts a backend on port **8001**.
- Template examples expect the `template/` directory (repository root) unless they create their own.
- You need to have Rupy installed (`maturin develop` or install the wheel).
- Press Ctrl+C to stop the server.