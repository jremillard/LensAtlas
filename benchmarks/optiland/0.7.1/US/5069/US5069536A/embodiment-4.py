"""Zoom lens, 8 elements, 35 to 70 mm, f/4.2 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d14, d16
    1: (1.677, 17.547, 5.998534),
    2: (10.58, 8.643, 20.033932),
    3: (17.478, 1.745, 37.810513),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -6.5112e-05, -7.168e-07, -1.443e-08),
}  # fmt: skip


def rows(d3, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (23.239, 1.7, 1.80518),  # 1
        (14.9, 5.3, 1.79952),
        (29.045, d3, None),
        (-24.829, 1.0, 1.7495),
        (127.336, 0.67, None),  # 5
        (38.868, 2.3, 1.6727),
        (-28.213, 1.96, None),
        (INF, 2.22, None),
        (-137.914, 1.91, 1.6223),
        (-23.03, 1.5, None),  # 10
        (-10.61, 1.0, 1.58362),
        (204.864, 1.0, None),
        (-238.928, 3.47, 1.68578),
        (-11.949, d14, None),
        (-37.672, 1.7, 1.6968),  # 15
        (113.816, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5069536A/embodiment-4")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
