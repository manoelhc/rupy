# Rupy

Build Python web apps on a Rust and Axum server. Define routes with Python decorators, then add middleware, uploads, templates, or a reverse proxy as your app grows.

[Project site](https://manoelhc.github.io/rupy/) · [PyPI](https://pypi.org/project/rupy-api/) · [Examples](examples/README.md)

## Quick start

Install Rupy in a virtual environment with CPython 3.13, 3.14, or 3.15.

```sh
pip install rupy-api
```

Save this as `app.py`.

```python
from rupy import Response, Rupy

app = Rupy()

@app.get("/hello/<name>")
def hello(request, name):
    message = f"Hello, {name}!"
    return Response(message)

if __name__ == "__main__":
    app.run()
```

Run `python app.py` and open [http://127.0.0.1:8000/hello/Ada](http://127.0.0.1:8000/hello/Ada). You’ll see `Hello, Ada!`.

## Explore Rupy

- **Build an API** with [route decorators](examples/method_decorators.py), [middleware](examples/MIDDLEWARE_README.md), and an [OpenAPI endpoint](examples/openapi_example.py).
- **Serve content** with [streaming uploads](examples/upload_example.py), [static files](examples/static_files_example.py), [Handlebars templates](TEMPLATE_DOCUMENTATION.md), and [reverse proxy routes](examples/reverse_proxy_example.py).
- **Observe requests** with [OpenTelemetry](examples/telemetry_example.py). See the [benchmark setup](benchmark/README.md) to reproduce performance measurements.

## Build from source

In a virtual environment with a supported Python version and stable Rust, run the following from the repository checkout.

```sh
pip install maturin
maturin develop --release
```

Rupy is available under the [MIT license](LICENSE).
