"""Zoom lens, 7 elements, 39.153 to 101.875 mm, f/4.6 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (15.94, 7.103675),
    2: (7.64, 30.846304),
    3: (2.5, 69.103857),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-22.07587, -2.05053e-05, -9.23154e-08, -4.30437e-09, 2.06797e-11),
    11: (0.05414, -1.07988e-06, -4.00107e-08, 1.80812e-10, -1.73956e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (15.333, 2.06, 1.60342),  # 1
        (24.597, 2.02, None),
        (-16.525, 1.5, 1.883),
        (22.717, 0.1, None),
        (19.38, 4.14, 1.58913),  # 5
        (-18.5, 0.82, None),
        (57.442, 3.26, 1.58913),
        (-20.57, 0.5, None),
        (INF, d9, None),
        (-48.111, 2.86, 1.702),  # 10
        (-19.835, 2.7, None),
        (-17.614, 1.5, 1.7725),
        (-151.741, 3.58, None),
        (-16.179, 1.5, 1.48749),
        (-42.012, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-19")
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
