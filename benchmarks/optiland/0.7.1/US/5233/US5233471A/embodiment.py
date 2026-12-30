"""Zoom lens, 10 elements, 10 to 60 mm, f/2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d13, d16, d18
    1: (2.16, 23.03, 10.39, 8.99, -0.04740874),
    2: (17.69, 7.5, 7.22, 12.16, -0.1582018),
    3: (24.76, 0.43, 10.55, 8.83, -0.2293074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.76e-06, -1.02e-09, -1.07e-12, 2.26e-14),
    10: (0.0, -2.29e-06, -2.59e-07, 8.29e-10, 1.12e-10),
    11: (0.0, 5.44e-05, -1.97e-07, -2.15e-09, 1.64e-10),
    16: (0.0, 6.99e-05, -4.19e-08, -1.16e-09, 1.33e-11),
}  # fmt: skip


def rows(d3, d8, d13, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (27.99, 1.71, 1.805),  # 1
        (19.62, 6.86, 1.589),
        (-173.25, d3, None),
        (32.12, 1.14, 1.834),
        (10.67, 3.92, None),  # 5
        (-13.3, 1.14, 1.697),
        (14.34, 3.29, 1.847),
        (-112.88, d8, None),
        (INF, 0.57, None),
        (16.53, 4.29, 1.589),  # 10
        (-26.78, 4.75, None),
        (-28.28, 1.14, 1.847),
        (100.0, d13, None),
        (18.66, 1.14, 1.785),
        (11.76, 5.71, 1.694),  # 15
        (-30.87, d16, None),
        (INF, 8.29, 1.517),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233471A/embodiment")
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
