"""Zoom lens, 6 elements, 8.7 to 24.37 mm, f/2.89 to 4.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.43  # no value depends on it

POSITIONS = {  # d4, d13, d15
    1: (22.96, 2.0, 1.479252),
    2: (2.37, 13.91, 1.469804),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000154229, -2.13864e-06, 3.0356e-08, -1.66397e-10),
    3: (-0.49162, -7.01495e-05, 1.30772e-06, -1.96926e-08, 1.29883e-10),
    6: (-0.31059, -3.46405e-06, -3.31471e-06, 5.35894e-08, 6.21595e-10),
    8: (-1.79783, 0.000150369, 3.64302e-06, -1.23242e-07, -6.40109e-10),
    12: (0.12787, 1.49907e-05, 2.15949e-06, -3.25275e-08, -2.25635e-10),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 1.5, 1.8061),  # 1
        (8.631, 2.31, None),
        (8.853, 2.41, 1.80517),
        (13.838, d4, None),
        (INF, 0.8, None),  # 5
        (12.412, 2.66, 1.497),
        (-26.433, 0.15, None),
        (8.921, 2.55, 1.497),
        (178.828, 3.03, None),
        (17.192, 0.7, 1.84665),  # 10
        (5.308, 5.89, None),
        (12.835, 2.06, 1.68893),
        (42.641, d13, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6611386B2/embodiment-2")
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
print(json.dumps(out))
