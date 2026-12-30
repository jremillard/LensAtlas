"""Zoom lens, 7 elements, 5.15 to 19.4 mm, f/3.26 to 6.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (16.42, 3.45, 4.11, 0.502244),
    2: (2.91, 17.45, 3.09, 0.533237),
    3: (1.8, 21.41, 2.8, 0.549188),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7596, 0.00137386, -6.0784e-06, -6.2327e-08, 4.79777e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (58.781, 1.4, 1.68343),  # 1
        (4.725, 3.01, None),
        (8.849, 2.0, 1.84666),
        (14.412, d4, None),
        (INF, 0.7, None),  # 5
        (8.077, 2.2, 1.48749),
        (-26.024, 0.1, None),
        (6.002, 2.4, 1.622992),
        (-7.902, 1.5, 1.834),
        (4.629, 0.55, None),  # 10
        (22.011, 1.5, 1.712995),
        (-24.802, d12, None),
        (37.187, 1.3, 1.772499),
        (-28.934, d14, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-4")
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
