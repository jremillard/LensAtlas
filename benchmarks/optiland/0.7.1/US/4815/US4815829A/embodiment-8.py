"""Zoom lens, 12 elements, 72.43 to 202.65 mm, f/3.71 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d21
    1: (1.88, 27.07, 48.289187),
    2: (31.65, 16.13, 51.731002),
    3: (45.29, 1.73, 64.669897),
}


def rows(d3, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (81.035, 2.8, 1.7495),  # 1
        (43.482, 11.3, 1.603),
        (-325.457, d3, None),
        (-173.865, 1.94, 1.8061),
        (90.58, 3.42, None),  # 5
        (-70.018, 1.69, 1.6968),
        (57.59, 1.404, None),
        (54.869, 4.98, 1.80518),
        (-96.741, 1.99, 1.7725),
        (120.298, d10, None),  # 10
        (137.585, 3.89, 1.72),
        (-108.709, 0.1, None),
        (72.702, 7.4, 1.53113),
        (-53.859, 1.85, 1.80518),
        (299.247, 0.29, None),  # 15
        (31.521, 5.06, 1.51633),
        (88.374, 28.94, None),
        (63.852, 6.81, 1.59551),
        (-123.29, 4.913, None),
        (-24.866, 1.65, 1.7725),  # 20
        (-85.786, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815829A/embodiment-8")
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
