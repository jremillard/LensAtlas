"""Zoom lens, 15 elements, 25.5 to 125 mm, f/3.3 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d14, d18, d27
    1: (1.21, 29.85, 3.63, 13.92, 38.37375),
    2: (8.7, 22.03, 0.5, 6.6, 48.7246),
    3: (26.4, 4.89, 6.98, 0.03, 48.2474),
    4: (29.6, 1.7, 0.5, 0.5, 54.00705),
}


def rows(d6, d13, d14, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (414.835, 3.5, 1.847),  # 1
        (50.369, 1.768, None),
        (52.721, 11.7, 1.743),
        (-203.797, 0.15, None),
        (41.688, 6.0, 1.806),  # 5
        (103.13, d6, None),
        (302.316, 2.0, 1.85),
        (14.793, 8.4, None),
        (-64.865, 2.0, 1.84),
        (44.117, 0.1, None),  # 10
        (28.093, 7.7, 1.739),
        (-19.503, 2.0, 1.651),
        (349.48, d13, None),
        (INF, d14, None),
        (42.981, 1.2, 1.847),  # 15
        (26.354, 1.858, None),
        (31.399, 3.3, 1.79),
        (-199.096, d18, None),
        (38.676, 2.0, 1.862),
        (20.56, 4.5, 1.547),  # 20
        (-128.19, 8.039, None),
        (70.468, 2.5, 1.619),
        (25.194, 6.1, 1.488),
        (-132.809, 1.984, None),
        (2798.444, 2.5, 1.863),  # 25
        (21.735, 6.1, 1.482),
        (-70.988, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4299454A/table-iv")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
