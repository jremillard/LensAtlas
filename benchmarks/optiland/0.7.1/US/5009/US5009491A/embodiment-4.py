"""Zoom lens, 10 elements, 9.2 to 26.5 mm, f/1.63 to 2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (37.053, 2.617, 0.8940019),
    2: (16.765, 9.115, 0.8942493),
    3: (2.8, 22.0, 0.8943831),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-125.846, 1.3, 1.6172),  # 1
        (13.652, 3.1, 1.80518),
        (21.561, d3, None),
        (5247.416, 1.0, 1.80518),
        (28.258, 3.1, 1.5168),  # 5
        (-28.191, 0.1, None),
        (21.573, 2.7, 1.58913),
        (-86.791, d8, None),
        (INF, 1.4, None),
        (6.994, 2.3, 1.744),  # 10
        (10.892, 1.0, None),
        (55.132, 1.8, 1.7569),
        (5.94, 2.3, None),
        (-21.548, 1.5, 1.6935),
        (-14.136, 0.1, None),  # 15
        (15.18, 2.2, 1.6935),
        (-49.648, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-4")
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
