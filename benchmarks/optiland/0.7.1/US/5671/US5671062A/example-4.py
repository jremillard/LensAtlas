"""Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8. Optiland 0.7.1.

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
    1: (1.89, 22.74, 8.86, 10.02, 0.01891534),
    2: (16.64, 7.99, 4.95, 13.93, 0.01065464),
    3: (23.92, 0.71, 8.15, 10.74, 0.01941538),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.42e-06, -2.1e-09, -6.99e-12, 1.6e-14),
    10: (0.0, -1.01e-05, -2.95e-07, 2.46e-09, 2.03e-10),
    11: (0.0, 5.85e-05, -2.12e-07, 8.33e-10, 2.65e-10),
    14: (0.0, -3.97e-05, -9.3e-08, -1.02e-09, 7.1e-11),
    15: (0.0, -4.61e-05, -1.18e-06, -6.23e-09, -7.11e-11),
    16: (0.0, 0.000107, -5.47e-08, 2.01e-10, 1.12e-10),
}  # fmt: skip


def rows(d3, d8, d13, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (27.48, 1.71, 1.805),  # 1
        (19.24, 6.86, 1.589),
        (-156.54, d3, None),
        (38.88, 1.14, 1.834),
        (10.5, 3.92, None),  # 5
        (-12.5, 1.14, 1.697),
        (14.37, 3.29, 1.847),
        (-73.9, d8, None),
        (INF, 0.57, None),
        (15.38, 4.29, 1.589),  # 10
        (-26.47, 5.09, None),
        (-30.71, 1.14, 1.847),
        (38.64, d13, None),
        (14.07, 1.14, 1.586),
        (9.37, 6.43, 1.492),  # 15
        (-17.11, d16, None),
        (INF, 8.29, 1.517),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5671062A/example-4")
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
