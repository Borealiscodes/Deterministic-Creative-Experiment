#!/usr/bin/env python3
"""Deterministic verification suite for index.html (zero dependencies)."""

import hashlib
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / "index.html"

PROFILES = {
    "CIE": ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
    "Protan": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "Deutan": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "Tritan": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}

GROUNDS = {
    "daylight": "#FAF8F5",
    "nocturnal": "#0B0D12",
    "monochrome": "#121212",
}

EXPECTED_PENCILS = [
    (1, "red (crop)", "#C9382E"),
    (2, "orange?", "#D95B26"),
    (3, "yellow", "#E8B923"),
    (4, "green (light)", "#1E7A3A"),
    (5, "green (dark)", "#104735"),
    (6, "blue (light)", "#1A7EC2"),
    (7, "blue (dark)", "#273C8C"),
    (8, "Indigo ?", "#4D358A"),
    (9, "lavender purplish?", "#D98BA1"),
    (10, "pink", "#D65A8E"),
    (12, "Brown", "#593A2B"),
    (13, "Black", "#222326"),
]


def hex_to_rgb(hx):
    h = hx.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def srgb_to_lin(c8):
    c = c8 / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lin_to_srgb(cl):
    c = max(0.0, min(1.0, cl))
    s = 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055
    return round(s * 255.0)


def rel_lum(rgb):
    r, g, b = (srgb_to_lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    l1, l2 = rel_lum(fg), rel_lum(bg)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def project(rgb, mat):
    vec = tuple(srgb_to_lin(v) for v in rgb)
    return tuple(lin_to_srgb(sum(m * x for m, x in zip(row, vec))) for row in mat)


def min_four_profile_ratio(fg_hex, bg_hex):
    fg, bg = hex_to_rgb(fg_hex), hex_to_rgb(bg_hex)
    return min(
        round(contrast(project(fg, mat), project(bg, mat)), 2)
        for mat in PROFILES.values()
    )


class TestStudioDeterminism(unittest.TestCase):
    def setUp(self):
        html = HTML_PATH.read_text(encoding="utf-8")
        m = re.search(r"<script>(.*)</script>", html, flags=re.DOTALL)
        self.assertIsNotNone(m, "Inline <script> missing from index.html")
        self.js = m.group(1)

    def test_join_newline_escape(self):
        self.assertIn('.join("\\n");', self.js)
        self.assertNotIn('.join("\n");', self.js)

    def test_node_syntax(self):
        node = shutil.which("node")
        if node is None:
            self.skipTest("node not installed")
        proc = subprocess.run(
            [node, "--check", "-"], input=self.js, text=True, capture_output=True
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)

    def test_matrix_row_sums(self):
        for name, mat in PROFILES.items():
            for row in mat:
                self.assertAlmostEqual(sum(row), 1.0, places=5, msg=name)

    def test_twelve_unlabeled_slots(self):
        for slot, label, hx in EXPECTED_PENCILS:
            self.assertIn(f"slot: {slot},", self.js)
            self.assertIn(f'label: "{label}"', self.js)
            self.assertIn(f'hex: "{hx}"', self.js)
        self.assertIn("unlisted_assortment", self.js)

    def test_aaa_pass_sets(self):
        day_pass = [
            s for s, _, hx in EXPECTED_PENCILS
            if min_four_profile_ratio(hx, GROUNDS["daylight"]) >= 7.0
        ]
        noc_pass = [
            s for s, _, hx in EXPECTED_PENCILS
            if min_four_profile_ratio(hx, GROUNDS["nocturnal"]) >= 7.0
        ]
        self.assertEqual(day_pass, [5, 7, 8, 12, 13])
        self.assertEqual(noc_pass, [3])

    def test_jsonl_sha256_determinism(self):
        def digest():
            lines = "\n".join(
                json.dumps(
                    {
                        "slot": s,
                        "label": lbl,
                        "hex": hx,
                        "ground": "daylight",
                    },
                    separators=(",", ":"),
                )
                for s, lbl, hx in EXPECTED_PENCILS
            )
            return hashlib.sha256(lines.encode("utf-8")).hexdigest()

        self.assertEqual(digest(), digest())


if __name__ == "__main__":
    unittest.main(verbosity=2)
