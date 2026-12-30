"""Zoom lens, 10 elements, 1 to 11.91 mm, f/1.85 to 2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d22
    1: (0.18, 4.79, 1.59, 1.012695),
    2: (3.49, 1.21, 0.73, 2.128229),
    3: (4.91, 0.27, 1.44, 0.94845),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0880668, -0.00763064, -0.00327887, -3.69625e-05, -0.00161667),
    14: (-1.73245e-11, -0.000143526, -0.00285539, -0.00145007, -0.000847327),
}  # fmt: skip


def rows(d6, d11, d14, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (33.501, 0.27, 1.84666),  # 1
        (6.372, 0.3, None),
        (10.526, 0.96, 1.6968),
        (-22.822, 0.05, None),
        (5.032, 1.0, 1.6968),  # 5
        (-1092.792, d6, None),
        (45.309, 0.18, 1.7859),
        (1.364, 0.79, None),
        (-3.106, 0.16, 1.72),
        (1.444, 0.68, 1.84666),  # 10
        (-19.691, d11, None),
        (INF, 0.34, None),
        (3.664, 0.79, 1.58313),
        (-22.698, d14, None),
        (3.803, 0.18, 1.84666),  # 15
        (1.826, 0.05, None),
        (1.888, 0.77, 1.48749),
        (-4.34, 0.23, None),
        (23.887, 0.43, 1.48749),
        (-6.068, 1.13, None),  # 20
        (INF, 1.13, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-11")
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
