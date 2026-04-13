# Local DB Viewer

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://badge.fury.io/py/dev-local-db-viewer.svg)](https://badge.fury.io/py/dev-local-db-viewer)
[![GitHub Stars](https://img.shields.io/badge/github-stars-placeholder-blue)](https://github.com/placeholder/dev-local-db-viewer)

**Local DB Viewer** is a lightweight, offline-first desktop tool designed for visualizing and querying local databases without the overhead of heavyweight client software. Built specifically for backend developers, Data Engineers, and QA Engineers, it provides a seamless Python-native environment to manage SQLite, PostgreSQL, and MySQL databases efficiently.

## Features

- **Offline & Secure**: All data remains local; no cloud transmission or heavy installation required.
- **Multi-DB Support**: Native support for SQLite, PostgreSQL, and MySQL via SQLAlchemy.
- **Visual Schema Explorer**: Interactive tree view for tables, views, stored procedures, and relationship mapping.
- **Advanced Query Editor**: Syntax-highlighted SQL interface with auto-validation and safe execution checks.
- **Real-time Data Grid**: Instantly view results with built-in sorting, filtering, and pagination controls.
- **Data Export**: One-click export functionality for reports (CSV, JSON, Excel).
- **Persistent Profiles**: Securely store and manage local connection credentials and default settings.
- **Query History**: Local indexing of recent queries and executed schemas for quick retrieval.

## Installation

Requires Python 3.8 or higher. Ensure you have the necessary C-compiler for specific DB drivers (e.g., `libpq-dev` for PostgreSQL).

```bash
pip install dev-local-db-viewer
```

*Optional system dependencies:*
- **PostgreSQL**: `sudo apt-get install libpq-dev python3-dev`
- **MySQL**: Ensure `mysqlclient` or `pymysql` is available in the environment.

## Quick Start

Launch the graphical interface via the command line or initialize a session programmatically.

**Command Line:**
```bash
local-db-viewer
```

**Python API:**
```python
from dev_local_db_viewer import LocalDBViewer

# Initialize and launch the desktop application
if __name__ == "__main__":