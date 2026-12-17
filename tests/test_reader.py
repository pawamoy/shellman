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

"""Tests for the `reader` module."""

from __future__ import annotations

from pathlib import Path

import pytest

from shellman import AliasTag, DocStream, PromptTag, TrapTag
from shellman._internal.reader import _preprocess_lines, _preprocess_stream
from tests.conftest import get_fake_script


def test_preprocess_stream() -> None:
    """Test pre-processing of a stream."""
    script = get_fake_script("simple.sh")

    with Path(script).open() as stream:
        assert list(_preprocess_stream(stream)) == [
            (script, 3, "## \\brief Just a demo"),
            (script, 4, "## \\desc This script actually does nothing."),
            (script, 8, "## \\option -h, --help"),
            (script, 9, "## Print this help and exit."),
            (script, 14, "## \\usage demo [-h]"),
        ]


def test_preprocess_lines() -> None:
    """Test pre-processing of lines."""
    script = get_fake_script("simple.sh")

    with Path(script).open() as stream:
        blocks = list(_preprocess_lines(_preprocess_stream(stream)))

    assert blocks


@pytest.mark.parametrize("prefix", ["\\", "@"])
def test_read_aliases_prompts_and_traps(prefix: str) -> None:
    """Keep repeated shell constructs and multiline descriptions in separate sections."""
    # Shell code between documentation blocks must not become documentation.
    script = f"""\
## {prefix}alias ll List all files.
## Include hidden files.
alias ll='ls -la'
## {prefix}prompt PS1 Show the current directory.
PS1='\\w$ '
## {prefix}trap EXIT Remove temporary files.
trap cleanup EXIT
## {prefix}alias gs
## Show the working tree status.
alias gs='git status'
## {prefix}prompt PS2
PS2='> '
## {prefix}trap INT
## Stop the current operation.
trap stop_operation INT
"""

    doc = DocStream(script.splitlines(keepends=True))

    assert doc.sections == {
        "alias": [
            AliasTag("ll", "List all files.\nInclude hidden files."),
            AliasTag("gs", "Show the working tree status."),
        ],
        "prompt": [PromptTag("PS1", "Show the current directory."), PromptTag("PS2", "")],
        "trap": [TrapTag("EXIT", "Remove temporary files."), TrapTag("INT", "Stop the current operation.")],
    }
