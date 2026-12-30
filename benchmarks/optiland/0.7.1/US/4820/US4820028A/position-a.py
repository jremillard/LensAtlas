"""Zoom lens with an elastic lens that keeps the focus, wide end, f = 1.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.051  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.041, 0.235, 1.805),  # 1
    (4.214, 0.883, 1.516),
    (-14.61, 0.013, None),
    (4.0, 0.541, 1.603),
    (25.089, 0.094, None),  # 5
    (18.52, 0.106, 1.773),
    (1.623, 0.387, None),
    (-2.015, 0.097, 1.697),
    (2.015, 0.284, 1.847),
    (-37.466, 3.048, None),  # 10
    (-1.992, 0.047, 1.565),
    (INF, 0.04, 1.697),
    (-19.477, 0.384, None),
    (12.026, 0.417, 1.697),
    (-2.363, 0.097, None),  # 15
    (2.452, 0.417, 1.564),
    (-7.619, 0.146, None),
    (-2.626, 0.113, 1.847),
    (-19.095, 0.013, None),
    (1.511, 0.532, 1.603),  # 20
    (-36.047, 0.829, None),
    (-2.711, 0.071, 1.834),
    (0.949, 0.245, None),
    (3.31, 0.248, 1.516),
    (-2.109, 0.013, None),  # 25
    (1.221, 0.47, 1.516),
    (-4.062, 0.532, None),
    (INF, 0.532, 1.516),
    (INF, 0.0, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4820028A/position-a")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
