"""Zoom projection lens, 12 elements, focal length 1 to 1.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22, d26
    1: (0.59719, 0.44406, 0.06929, 0.00578, -0.01247657),
    2: (0.35991, 0.32308, 0.23438, 0.19894, -0.01799245),
    3: (0.25599, 0.25843, 0.33279, 0.26912, -0.0216501),
}


def rows(d6, d12, d15, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (2.47779, 0.17159, 1.80642),  # 1
        (15.68766, 0.13134, None),
        (2.9076, 0.06204, 1.51872),
        (0.83095, 0.30886, None),
        (-1.86676, 0.0446, 1.59143),  # 5
        (1.91696, d6, None),
        (-4.97631, 0.0543, 1.70442),
        (1.60674, 0.04847, None),
        (1.82108, 0.22909, 1.73234),
        (-1.59524, 0.00388, None),  # 10
        (1.24073, 0.117, 1.80811),
        (3.85365, d12, None),
        (INF, 0.38493, None),
        (2.13682, 0.07151, 1.48915),
        (-3.93736, d15, None),  # 15
        (3.51202, 0.05818, 1.48915),
        (0.81923, 0.24018, None),
        (-0.52154, 0.04166, 1.76167),
        (1.91104, 0.22892, 1.49846),
        (-0.76424, 0.0039, None),  # 20
        (6.57558, 0.21874, 1.62287),
        (-1.07109, d22, None),
        (2.17006, 0.1557, 1.80634),
        (-5.59157, 0.38825, None),
        (INF, 0.91734, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7773309B2/example-4")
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
