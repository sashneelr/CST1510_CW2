"""Automated tests for the coursework application."""

import sqlite3
from app_model.schema import create_user_table
from app_model.users import register_user, login_user
def test_register_user():
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    success, message = register_user(conn, "testuser", "Test12345")
    assert success is True
    conn.close()


def test_duplicate_username():
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    success, message = register_user(conn, "testuser", "Test12345")
    success, message = register_user(conn, "testuser", "Test12345")
    assert success is False
    conn.close()

def test_correct_login():
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    success, message = register_user(conn, "testuser", "Test12345")
    success, message = login_user(conn, "testuser", "Test12345")
    assert success is True
    conn.close()


def test_wrong_password():
        conn = sqlite3.connect(":memory:")
        create_user_table(conn)
        success, message = register_user(conn, "testuser", "Wrong123")
        success, message = login_user(conn, "testuser", "Test12345")
        assert success is False
        conn.close()

import pytest
import sqlite3
from app_model.schema import create_user_table
def test_create_user_table():
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    result = conn.execute(
        "SELECT name FROM sqlite_master WHERE name='users'"
    ).fetchone()

    assert result is not None
    conn.close()