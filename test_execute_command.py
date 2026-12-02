"""Tests for execute_command shell operator detection."""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from peacock_server import _detect_shell_operators


# ── Must reject ───────────────────────────────────────────────────────────────

def test_rejects_semicolon():
    assert _detect_shell_operators("echo a; echo b") != []

def test_rejects_pipe():
    assert _detect_shell_operators("ls | wc -l") != []

def test_rejects_redirect_out():
    assert _detect_shell_operators("cat x > y") != []

def test_rejects_and_and():
    assert _detect_shell_operators("a && b") != []

def test_rejects_command_substitution():
    assert _detect_shell_operators("echo $(id)") != []

def test_rejects_background():
    assert _detect_shell_operators("sleep 1 &") != []


# ── Must allow ────────────────────────────────────────────────────────────────

def test_allows_simple_command():
    assert _detect_shell_operators("ls -la") == []

def test_allows_bash_c_with_pipe():
    assert _detect_shell_operators('bash -c "ls | wc -l"') == []

def test_allows_quoted_pipe_in_grep():
    assert _detect_shell_operators('grep "a|b" file') == []

def test_allows_single_quoted_semicolon():
    assert _detect_shell_operators("echo 'x;y'") == []
