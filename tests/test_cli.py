# SPDX-License-Identifier: ISC
#
# ISC License
#
# Copyright (c) 2020, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

"""Tests for the CLI."""

from __future__ import annotations

import pytest

from shellman import do_groffautoemphasis, do_groffautostrong, do_smartwrap, main
from shellman._internal import debug
from tests.conftest import get_fake_script


def test_main() -> None:
    """Basic CLI test."""
    assert main([]) == 1
    assert main(["-c", "hello=world"]) == 0
    assert main([get_fake_script("simple.sh")]) == 0


def test_show_help(capsys: pytest.CaptureFixture) -> None:
    """Show help.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    with pytest.raises(SystemExit):
        main(["-h"])
    captured = capsys.readouterr()
    assert "shellman" in captured.out


@pytest.mark.parametrize(
    ("template", "headings"),
    [
        ("helptext", ["Aliases:", "Prompts:", "Traps:"]),
        ("manpage", ['.SH "ALIASES"', '.SH "PROMPTS"', '.SH "TRAPS"']),
        ("manpage.md", ["**ALIASES**", "**PROMPTS**", "**TRAPS**"]),
        ("wikipage", ["## Aliases", "## Prompts", "## Traps"]),
    ],
)
def test_render_aliases_prompts_and_traps(template: str, headings: list[str], capsys: pytest.CaptureFixture) -> None:
    """Render shell constructs in each full documentation template."""
    result = main(["-t", template, get_fake_script("shellrc.sh")])

    output = capsys.readouterr().out

    assert result == 0
    for heading in headings:
        assert heading in output

    # Every entry and both lines of each multiline description must be visible.
    for text in (
        "ll",
        "List all files.",
        "Include hidden files.",
        "gs",
        "Show the working tree status.",
        "PS1",
        "Show the current directory.",
        "End with a dollar sign.",
        "PS2",
        "Mark a continued command.",
        "EXIT",
        "Remove temporary files.",
        "Run after successful and failed commands.",
        "INT",
        "Stop the current operation.",
    ):
        assert text in output

    if template == "wikipage":
        assert "[Aliases](#aliases)" in output
        assert "[Prompts](#prompts)" in output
        assert "[Traps](#traps)" in output

    # Scripts without the new tags must not gain empty sections or TOC entries.
    assert main(["-t", template, get_fake_script("simple.sh")]) == 0

    output = capsys.readouterr().out

    for heading in headings:
        assert heading not in output
    assert "[Aliases](#aliases)" not in output
    assert "[Prompts](#prompts)" not in output
    assert "[Traps](#traps)" not in output


def test_do_groffautoemphasis() -> None:
    """Test Groff auto-emphasis on uppercase words."""
    string = "I'm SO emphaSIzed!"
    assert do_groffautoemphasis(string) == "I'm \\fISO\\fR emphaSIzed!"


def test_do_groffautostrong() -> None:
    """Test Groff auto-strong on words prefixed with `-` or `--`."""
    string = "I'm -so --strong!"
    assert do_groffautostrong(string) == "I'm \\fB-so\\fR \\fB--strong\\fR!"


def test_do_smartwrap() -> None:
    """Test smart-wrapping algorithm."""
    text = (
        "Some text.\n\n"
        "A very long line: Lorem ipsum dolor sit amet, "
        "consectetur adipiscing elit, sed do eiusmod tempor incididunt "
        "ut labore et dolore magna aliqua."
    )
    code_blocks = (
        "Code block:\n  hello\nEnd.\n\n  "
        "another code block\n  with very long lines: "
        "Lorem ipsum dolor sit amet, consectetur "
        "adipiscing elit, sed do eiusmod tempor incididunt "
        "ut labore et dolore magna aliqua."
    )

    assert (
        do_smartwrap(text, width=40) == "    Some text.\n\n"
        "    A very long line: Lorem ipsum dolor\n"
        "    sit amet, consectetur adipiscing\n"
        "    elit, sed do eiusmod tempor\n"
        "    incididunt ut labore et dolore magna\n"
        "    aliqua."
    )
    assert (
        do_smartwrap(code_blocks, width=40) == "    Code block:\n"
        "      hello\n"
        "    End.\n\n"
        "      another code block\n"
        "      with very long lines: Lorem ipsum dolor sit amet, "
        "consectetur adipiscing elit, sed do eiusmod tempor incididunt "
        "ut labore et dolore magna aliqua."
    )


def test_show_version(capsys: pytest.CaptureFixture) -> None:
    """Show version.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    with pytest.raises(SystemExit):
        main(["-V"])
    captured = capsys.readouterr()
    assert debug._get_version() in captured.out


def test_show_debug_info(capsys: pytest.CaptureFixture) -> None:
    """Show debug information.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    with pytest.raises(SystemExit):
        main(["--debug-info"])
    captured = capsys.readouterr().out.lower()
    assert "python" in captured
    assert "system" in captured
    assert "environment" in captured
    assert "packages" in captured
