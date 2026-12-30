"""Zoom lens, 11 elements, 39.5 to 100.8 mm, f/4.66 to 6.38. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d19, d23
    1: (1.709, 12.442, 20.452, 9.619795),
    2: (12.374, 8.97, 10.339, 26.35472),
    3: (17.912, 5.302, 2.027, 53.02688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -2.0573e-07, -1.7169e-08, -1.6365e-11, 4.4883e-12),
}  # fmt: skip


def rows(d6, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (349.9503, 1.5, 1.80518),  # 1
        (42.193, 1.0973, None),
        (70.9524, 3.57, 1.63854),
        (-382.0492, 0.2, None),
        (32.5644, 4.5, 1.54814),  # 5
        (-220.5084, d6, None),
        (-47.9514, 1.2622, 1.735),
        (16.4175, 0.6324, None),
        (18.1342, 2.7671, 1.80518),
        (60.365, d10, None),  # 10
        (INF, 2.35, None),
        (-80.2003, 2.6, 1.62374),
        (-23.3793, 0.1624, None),
        (18.1182, 3.432, 1.56873),
        (-82.4988, 0.8538, None),  # 15
        (-28.6287, 1.6178, 1.8061),
        (26.6319, 2.1808, None),
        (87.2734, 3.2322, 1.56873),
        (-20.1861, d19, None),
        (-38.1009, 3.65, 1.7495),  # 20
        (-20.1587, 2.9373, None),
        (-18.0802, 1.6014, 1.7725),
        (418.7028, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4822152A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
