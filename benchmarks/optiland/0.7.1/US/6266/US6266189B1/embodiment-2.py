"""Zoom lens, 13 elements, 82.6 to 234 mm, f/4.6 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d20, d25
    1: (3.3, 2.0, 23.629, 17.85, 29.182885),
    2: (23.941, 4.0, 8.887, 6.911, 51.326184),
    3: (31.837, 6.0, 1.306, 0.874, 76.785413),
}


def rows(d5, d9, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (97.792, 1.7, 1.61293),  # 1
        (46.299, 6.46, 1.4931),
        (-184.667, 0.1, None),
        (50.563, 3.82, 1.4931),
        (241.312, d5, None),  # 5
        (-71.122, 1.83, 1.713),
        (33.113, 1.0, None),
        (20.179, 2.0, 1.51728),
        (24.487, d9, None),
        (30.032, 1.215, 1.51728),  # 10
        (19.448, 1.0, None),
        (26.836, 2.75, 1.67339),
        (117.377, d13, None),
        (INF, 1.38, None),
        (73.885, 1.3, 1.84666),  # 15
        (28.089, 2.46, None),
        (46.118, 2.84, 1.5168),
        (-60.125, 0.4, None),
        (34.079, 4.55, 1.5168),
        (-44.058, d20, None),  # 20
        (512.839, 1.08, 1.713),
        (24.541, 1.54, None),
        (-133.326, 3.48, 1.67339),
        (-17.645, 1.13, 1.7545),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6266189B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
