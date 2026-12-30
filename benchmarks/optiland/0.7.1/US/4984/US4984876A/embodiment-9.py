"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.63. Optiland 0.7.1.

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
    1: (11.434, 2.9, 0.6008628),
    2: (6.261, 9.569, 0.6008624),
    3: (1.0, 13.063, 0.6008749),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (26.667, 1.3, 1.84666),  # 1
        (18.416, 1.2, None),
        (21.997, 3.8, 1.713),
        (-123.452, d4, None),
        (-56.919, 1.0, 1.713),  # 5
        (9.489, 1.7, None),
        (9.877, 2.3, 1.84666),
        (12.643, d8, None),
        (INF, 1.7, None),
        (-44.421, 2.1, 1.7725),  # 10
        (-15.558, 0.1, None),
        (8.742, 2.7, 1.7725),
        (-222.09, 0.6, None),
        (-28.988, 4.007, 1.80518),
        (7.07, 1.28, None),  # 15
        (17.346, 3.5, 1.78831),
        (-16.442, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-9")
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
