"""Zoom lens, 8 elements, 1 to 2 mm, f/3.5 to 4.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d17, d19
    1: (1.24, 0.61, 0.66, 0.132),
    2: (0.71, 1.28, 0.52, 0.140046),
    3: (0.13, 1.52, 0.87, 0.140269),
}


def rows(d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (71.428, 0.15, 1.712995),  # 1
        (-5.844, 0.03, None),
        (3.723, 0.08, 1.719995),
        (0.685, 0.21, None),
        (-9.539, 0.07, 1.517417),  # 5
        (2.897, 0.03, None),
        (0.991, 0.19, 1.84666),
        (1.762, d8, None),
        (INF, 0.01, None),
        (0.974, 0.29, 1.882997),  # 10
        (-1.815, 0.02, None),
        (-1.225, 0.26, 1.761821),
        (0.82, 0.07, None),
        (2.229, 0.29, 1.712995),
        (-1.672, d15, None),  # 15
        (3.307, 0.19, 1.696797),
        (-10.0, d17, None),
        (INF, 0.31, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813091B2/embodiment-3")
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
