"""Zoom lens, 12 elements, 52.43 to 194 mm, f/4.4 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.5, 24.2, 40.950675),
    2: (32.1, 7.7, 52.76623),
    3: (37.4, 0.1, 62.948482),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (111.02, 1.0, 1.834),  # 1
        (49.68, 4.3, 1.497),
        (5398.88, 0.1, None),
        (65.08, 4.1, 1.4875),
        (-207.98, d5, None),  # 5
        (-273.31, 2.9, 1.7552),
        (-25.11, 1.0, 1.6204),
        (40.08, 2.7, None),
        (-26.53, 1.0, 1.651),
        (-1937.26, d10, None),  # 10
        (INF, 1.5, None),
        (54.7, 4.7, 1.5163),
        (-20.93, 1.0, 1.7552),
        (-54.03, 0.1, None),
        (23.26, 3.9, 1.4875),  # 15
        (1935.87, 20.8, None),
        (52.21, 1.0, 1.651),
        (13.64, 3.7, 1.5814),
        (-92.49, 1.6, None),
        (-16.2, 1.5, 1.744),  # 20
        (-41.82, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7274519B2/table-1")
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
