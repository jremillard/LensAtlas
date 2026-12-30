"""Zoom projection lens, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d25
    1: (0.2538, 0.3171, 0.0286, 0.2713, 0.233041),
    2: (0.1852, 0.2152, 0.1582, 0.3124, 0.232912),
    3: (0.1342, 0.1255, 0.2738, 0.3374, 0.232936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.4166, 0.03633, -0.02045, 0.0007839, 0.00134),
}  # fmt: skip


def rows(d5, d11, d14, d16, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (1.2486, 0.0563, 1.80519),  # 1
        (0.7031, 0.009, 1.52771),
        (0.6627, 0.3645, None),
        (-1.3791, 0.0466, 1.497),
        (4.2344, d5, None),  # 5
        (-13.3753, 0.147, 1.816),
        (-1.8031, 0.0073, None),
        (1.3149, 0.2174, 1.83481),
        (-12.3879, 0.4246, None),
        (-13.4357, 0.0384, 1.4875),  # 10
        (1.2583, d11, None),
        (1.6676, 0.1852, 1.51633),
        (-0.8194, 0.0348, 1.834),
        (-1.257, d14, None),
        (2.2313, 0.0348, 1.60342),  # 15
        (0.9515, d16, None),
        (-0.5906, 0.0419, 1.84667),
        (2.763, 0.2834, 1.603),
        (-0.8988, 0.0072, None),
        (24.9171, 0.2414, 1.83481),  # 20
        (-1.4189, 0.0073, None),
        (2.5056, 0.1848, 1.834),
        (-7.7238, 0.0359, None),
        (INF, 1.2906, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6738196B2/embodiment-4")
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
print(json.dumps(out))
