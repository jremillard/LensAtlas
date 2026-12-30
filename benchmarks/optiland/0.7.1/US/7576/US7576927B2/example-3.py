"""Zoom lens, 7 elements, 6.6 to 31 mm, f/3.9 to 6.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.0, 15.22, 2.66, 4.91),
    2: (6.25, 7.53, 8.02, 5.85),
    3: (12.44, 1.09, 13.67, 7.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.62733e-05, 4.81423e-07, 4.22972e-09, 1.82176e-11),
    2: (0.0, -2.41504e-05, 1.48012e-06, -2.2125e-08, 2.85635e-10),
    3: (0.0, 0.000171598, -1.51301e-06, 5.08264e-09, 5.24438e-10),
    4: (0.0, -0.000361635, 6.81719e-06, -6.47927e-07, 1.06089e-08),
    8: (0.0, -0.000127685, -6.00544e-05, 1.3887e-05, -1.21712e-06),
    9: (0.0, 0.000538902, -5.75614e-05, 1.06642e-05, -7.48693e-07),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.571, 2.73, 1.497),  # 1
        (-39.71, d2, None),
        (-19.292, 0.81, 1.8061),
        (6.493, 1.4, None),
        (11.234, 1.61, 1.92286),  # 5
        (29.14, d6, None),
        (INF, 0.26, None),
        (5.949, 1.75, 1.63825),
        (-38.576, 0.12, None),
        (7.439, 1.9, 1.72916),  # 10
        (-52.207, 0.7, 1.84666),
        (3.776, d12, None),
        (22.676, 2.47, 1.70154),
        (-19.902, d14, None),
        (INF, 0.81, 1.54771),  # 15
        (INF, 0.57, None),
        (INF, 0.47, 1.51633),
        (INF, 0.64, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576927B2/example-3")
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
