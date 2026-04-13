import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import re
import typing
from sqlalchemy import create_engine, text
import pandas as pd
import sqlite3
import psycopg2

try:
    import psycopg2
except ImportError:
    psycopg2 = None

SQL_KEYWORDS = [
    "SELECT", "FROM", "WHERE", "INSERT", "UPDATE", "DELETE", "DROP", "CREATE", "ALTER",
    "JOIN", "ON", "AND", "OR", "ORDER", "BY", "GROUP", "LIMIT", "OFFSET", "HAVING",
    "UNION", "DISTINCT", "AS", "NULL", "IS", "LIKE", "NOT", "EXISTS"
]

SQL_COLORS = {
    "keyword": "blue",
    "string": "darkgreen",
    "comment": "gray",
    "number": "red"
}

class QueryEditor(tk.Frame):
    """
    A lightweight desktop component for safe SQL query execution with syntax highlighting.
    Supports SQLite, PostgreSQL, and SQLAlchemy engines.
    
    Args:
        master: The parent Tkinter widget.
    
    Attributes:
        engine: SQLAlchemy engine instance.
        connection_str: Current database connection string.
    """
    
    def __init__(self, master: typing.Optional[tk.Tk] = None) -> None:
        """Initialize the SQL Query Editor interface."""
        super().__init__(master)
        self.master = master
        
        self.engine = None
        self.connection_str = ""
        self.last_query = ""
        self.highlight_timeout = None
        self.is_dangerous_query = False

        self._create_widgets()
        self._configure_syntax_highlighting()
        
        self._bind_events()

    def _create_widgets(self) -> None:
        """Create and layout the UI components."""
        # Query Input Section
        query_frame = ttk.LabelFrame(self, text="SQL Query Editor")
        query_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.text = scrolledtext.ScrolledText(
            query_frame, wrap=tk.WORD, height=10, font=("Consolas", 10)
        )
        self.text.pack(fill=tk.BOTH, expand=True)

        # Controls Frame
        controls_frame = ttk.Frame(query_frame)
        controls_frame.pack(fill=tk.X, pady=(5, 0))

        ttk.Button(
            controls_frame, text="Execute Query", command=self.execute_query, width=15
        ).pack(side=tk.LEFT,