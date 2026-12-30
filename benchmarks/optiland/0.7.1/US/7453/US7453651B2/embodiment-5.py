"""Zoom lens, 7 elements, 6.26 to 17.84 mm, f/2.88 to 5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (15.27, 3.64, 0.49, 0.504163),
    2: (7.35, 2.34, 4.87, 0.520077),
    3: (2.34, 1.29, 11.55, 0.515919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00040355, -4.28609e-05, 1.76131e-06, -3.57512e-08, 3.82707e-10, -2.3254e-12, 9.28144e-15),
    2: (0.0, 0.000171896, -4.49118e-05, 2.78647e-07, 3.78293e-08, -5.34599e-10, -2.23641e-11, 2.16889e-13),
    7: (0.0, -0.000692098, -1.58003e-05, -7.7101e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.000340368, -4.3629e-05, -6.64013e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000472582, 3.48734e-05, 1.296e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (43.53, 0.72, 1.76802),  # 1
        (6.014, 2.52, None),
        (8.465, 1.65, 1.84666),
        (12.74, d4, None),
        (8.642, 1.2, 1.497),  # 5
        (108.053, 0.1, None),
        (4.408, 1.94, 1.497),
        (31.203, 0.81, None),
        (5.627, 0.4, 2.1312),
        (3.302, 2.7, None),  # 10
        (54.71, 1.36, 1.5927),
        (-7.874, d12, None),
        (-7.408, 0.8, 1.5247),
        (-32.229, d14, None),
        (INF, 0.64, 1.54892),  # 15
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-5")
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
