# Host Scanner

This repository contains a simple host scanner implemented in both Python and Go.

## Table of Contents

* [Features](#features)
* [Installation](#installation)
* [Usage](#usage)

## Features

This project includes two separate implementations of a host scanner:

* A Python version.
* A Go version.

Both are command-line interface (CLI) applications.

## Installation

### Python

1. Clone the repository:
   ```bash
   git clone <repository-url> 
   cd host-scanner 
   ```
2. Navigate to the Python directory:
   ```bash
   cd python
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Go

1. Clone the repository:
   ```bash
   git clone <repository-url> 
   cd host-scanner 
   ```
2. Navigate to the Go directory:
   ```bash
   cd go
   ```
3. Download the dependencies:
   ```bash
   go mod tidy
   ```
4. Build the application:
   ```bash
   go build .
   ```

## Usage

### Python

```bash
usage: main.py [-h] [--workers WORKERS] [-l]

Scan a subnet or IP address

options:
  -h, --help         show this help message and exit
  --workers WORKERS  Provide the max number of workers
  -l, --live         Show a live output of pings
```

### Go

```bash
./host-scanner -h   
Usage of ./host-scanner:
  -live
        Show a live output of pings
```
