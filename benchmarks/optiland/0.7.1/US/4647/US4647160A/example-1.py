"""Wide-angle zoom lens, 9 elements, 100 to 189 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (65.1762, 4.1667, 109.1814),
    2: (27.5967, 26.4948, 109.1812),
    3: (2.0509, 55.1514, 109.1846),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (82.39, 4.31, 1.6968),  # 1
        (45.34, 21.7, None),
        (-328.65, 3.75, 1.6968),
        (252.09, 1.12, None),
        (67.23, 7.42, 1.7552),  # 5
        (103.13, d6, None),
        (83.86, 8.39, 1.6968),
        (-288.84, 5.56, None),
        (46.77, 11.62, 1.59551),
        (-243.86, 2.5, 1.80518),  # 10
        (146.6, 2.2, None),
        (-638.19, 6.95, 1.80518),
        (43.96, 11.3, None),
        (182.85, 6.93, 1.6727),
        (-90.59, d15, None),  # 15
        (133.5, 4.17, 1.48749),
        (93.05, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647160A/example-1")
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
