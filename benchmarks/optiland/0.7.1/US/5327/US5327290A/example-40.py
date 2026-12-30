"""Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (10.754, 11.930694),
    2: (4.921, 31.570906),
    3: (2.196, 49.667139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.08607, -7.8212e-05, -5.4025e-07, -1.195e-08, 2.0314e-10, -3.8096e-12),
    3: (0.0057, 3.0998e-05, 3.3398e-07, 9.4506e-10, 0.0, 0.0),
    5: (-0.01407, 4.7405e-05, -2.9894e-07, 6.4291e-09, -5.9906e-11, 2.0875e-14),
    7: (-0.21727, -1.8788e-05, -3.1898e-07, 1.6678e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (18.47, 4.0, 1.84666),  # 1
        (11.545, 4.333, None),
        (39.577, 4.52, 1.5168),
        (-11.521, d4, None),
        (-23.871, 3.142, 1.5834),  # 5
        (-18.796, 5.928, None),
        (-11.123, 1.044, 1.7425),
        (-38.151, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-40")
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
