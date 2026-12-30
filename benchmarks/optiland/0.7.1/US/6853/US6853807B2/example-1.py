"""Zoom lens, 9 elements, 5.1 to 14.7 mm, f/2.24 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d12, d14, d18
    1: (12.037, 2.038, 2.546, 1.01145),
    2: (4.771, 7.101, 1.749, 1.015176),
    3: (1.0, 13.534, 0.5, 1.019624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00017088362, -5.9468528e-07, 1.7670065e-07, -2.1232398e-10),
    6: (0.0, -0.00078520204, -1.8852025e-05, -2.2264586e-07, 6.2844746e-09),
    12: (0.0, 0.0012126439, 6.8930495e-05, -2.9394404e-06, 4.6789735e-07),
    13: (0.0, -0.0016889906, 4.1032113e-05, -6.7973071e-06, 2.2276351e-07),
}  # fmt: skip


def rows(d8, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (17.487, 1.0, 1.733922),  # 1
        (10.704, 3.877, None),
        (INF, 12.4, 1.84666),
        (INF, 1.5, None),
        (213.855, 1.0, 1.61203),  # 5
        (5.36, 1.317, None),
        (9.257, 1.649, 1.84666),
        (23.872, d8, None),
        (INF, 0.6, None),
        (6.464, 6.219, 1.7545),  # 10
        (-7.306, 1.0, 1.84666),
        (33.98, d12, None),
        (-17.735, 3.475, 1.5251),
        (-5.8, d14, None),
        (-10.504, 1.0, 1.48749),  # 15
        (-32.714, 0.109, None),
        (INF, 2.0, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853807B2/example-1")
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
