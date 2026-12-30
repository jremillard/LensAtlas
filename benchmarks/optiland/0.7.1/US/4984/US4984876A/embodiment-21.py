"""Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (8.398, 2.5, 1.6, 2.0, 0.1229042),
    2: (4.383, 6.515, 1.495, 2.105, 0.1229694),
    3: (1.0, 9.898, 1.727, 1.873, 0.1228177),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (21.317, 1.2, 1.84666),  # 1
        (14.351, 1.2, None),
        (16.766, 4.5, 1.713),
        (-90.68, d4, None),
        (-80.837, 0.9, 1.713),  # 5
        (6.961, 1.5, None),
        (7.082, 2.0, 1.84666),
        (8.12, d8, None),
        (INF, d9, None),
        (8.607, 3.0, 1.78831),  # 10
        (-19.673, 1.9, None),
        (-7.328, 2.7, 1.84666),
        (12.548, 0.7, None),
        (-159.427, 3.1, 1.78831),
        (-9.046, 0.1, None),  # 15
        (11.398, 3.0, 1.78831),
        (240.408, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-21")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
