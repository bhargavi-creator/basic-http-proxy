# Basic HTTP Proxy Server

## Overview
This is a simple HTTP proxy server in Python that listens on port **8080**, forwards HTTP GET requests, and returns responses.

## How It Works
1. You configure your browser to use `localhost:8080` as HTTP proxy.
2. The proxy receives the request.
3. It forwards the request to the real website.
4. It returns the website’s response to your browser.

## Run
```bash
python3 simple_proxy.py

