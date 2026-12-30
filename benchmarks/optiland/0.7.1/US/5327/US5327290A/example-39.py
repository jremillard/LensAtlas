"""Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6. Optiland 0.7.1.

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
    1: (13.287, 6.233265),
    2: (8.172, 17.526125),
    3: (4.4, 32.844552),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.3111, 0.000112, 8.4687e-07, -1.2491e-08),
    2: (0.1805, 0.00027319, 2.8523e-06, 1.2017e-08),
    5: (-0.36333, 2.4033e-05, 1.1763e-07, 1.0013e-09),
    7: (-0.15039, -4.0555e-06, -1.9877e-07, 8.1245e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-23.152, 3.2, 1.5834),  # 1
        (-128.929, 1.5, None),
        (47.394, 8.556, 1.51728),
        (-11.107, d4, None),
        (-19.81, 3.0, 1.5834),  # 5
        (-14.782, 5.5, None),
        (-10.603, 1.044, 1.8075),
        (-36.267, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-39")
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
