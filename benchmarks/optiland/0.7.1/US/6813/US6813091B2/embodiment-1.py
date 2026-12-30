"""Zoom lens, 8 elements, 1 to 2 mm, f/3.45 to 5. Optiland 0.7.1.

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
    1: (1.526, 0.541, 0.655, 0.126582),
    2: (0.96, 1.38, 0.37, 0.134939),
    3: (0.3, 2.0, 0.3, 0.23298),
}


def rows(d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (83.333, 0.18, 1.712995),  # 1
        (-7.791, 0.03, None),
        (3.184, 0.09, 1.719995),
        (0.815, 0.33, None),
        (-11.429, 0.08, 1.517417),  # 5
        (2.498, 0.03, None),
        (1.21, 0.22, 1.84666),
        (2.221, d8, None),
        (INF, 0.12, None),
        (1.08, 0.43, 1.882997),  # 10
        (-2.316, 0.03, None),
        (-1.427, 0.2, 1.761821),
        (0.901, 0.05, None),
        (2.167, 0.38, 1.712995),
        (-1.951, d15, None),  # 15
        (3.15, 0.22, 1.696797),
        (-11.667, d17, None),
        (INF, 0.37, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813091B2/embodiment-1")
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
