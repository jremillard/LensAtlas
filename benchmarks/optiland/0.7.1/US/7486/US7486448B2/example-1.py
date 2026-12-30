"""Zoom lens, 7 elements, 4.71 to 16.98 mm, f/2.89 to 5.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (12.3, 3.22, 4.02, 0.526711),
    2: (3.32, 10.86, 3.67, 0.546922),
    3: (0.79, 19.14, 2.7, 0.581209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.73311, 4.70062e-05, 1.09574e-06, -1.2488e-08, -1e-10),
    2: (-1.78382, 0.00165677, -8.711e-06, 5.06153e-07, -6.61065e-09),
    6: (-0.313943, -0.00016025, 1.59248e-06, 0.0, -3.5e-08),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (33.382, 1.35, 1.86),  # 1
        (4.471, 2.37, None),
        (8.531, 1.55, 1.92286),
        (15.401, d4, None),
        (INF, -0.49, None),  # 5
        (4.121, 1.9, 1.76614),
        (6.575, 0.62, 1.72825),
        (3.619, 0.51, None),
        (8.089, 0.5, 1.805181),
        (4.135, 2.2, 1.620411),  # 10
        (-12.553, d11, None),
        (14.99, 1.35, 1.622992),
        (89.039, d13, None),
        (INF, 0.22, 1.54427),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486448B2/example-1")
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
