"""Zoom lens, 8 elements, 19.7 to 10.2 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (11.414, 3.1, 1.179022),
    2: (6.279, 9.601, 1.178954),
    3: (1.0, 13.062, 1.178847),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.778, 1.4, 1.84666),  # 1
        (18.868, 1.2, None),
        (22.955, 4.2, 1.713),
        (-100.876, d4, None),
        (-82.74, 1.0, 1.713),  # 5
        (9.729, 1.7, None),
        (9.737, 2.5, 1.84666),
        (11.429, d8, None),
        (INF, 1.5, None),
        (10.873, 3.9, 1.78831),  # 10
        (-35.301, 2.6, None),
        (-10.552, 4.7, 1.84666),
        (14.41, 0.9, None),
        (106.55, 3.3, 1.7725),
        (-12.358, 0.1, None),  # 15
        (12.235, 3.9, 1.7725),
        (123.957, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-7")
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
