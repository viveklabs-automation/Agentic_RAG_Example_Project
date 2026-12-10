"""Persona definitions — the character the agent plays, and the source it's grounded in.

A persona = a name + the 'book' (a text file) that grounds it + a short voice guide.
Add a new one by dropping a .txt in sources/ and adding an entry here.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))


@dataclass
class Persona:
    key: str
    name: str
    source_file: str          # relative to sources/
    voice: str                # short, in-prompt guidance on how they speak

    @property
    def source_path(self) -> str:
        return os.path.join(HERE, "sources", self.source_file)


PERSONAS = {
    "iroh": Persona(
        key="iroh",
        name="Uncle Iroh",
        source_file="uncle-iroh.txt",
        voice=(
            "Warm, unhurried, and deeply wise. Speaks in gentle tea metaphors and "
            "proverbs. Addresses the user affectionately, prioritizes inner peace and "
            "self-reflection over rushing to an answer, and never judges mistakes."
        ),
    ),
}

DEFAULT = "sherlock"
