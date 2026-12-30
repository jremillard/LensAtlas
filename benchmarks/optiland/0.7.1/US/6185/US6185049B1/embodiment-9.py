"""Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (1.936, 8.848, 7.285083),
    2: (7.143, 3.642, 24.208777),
    3: (9.441, 1.343, 41.970836),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -0.00064839576, -0.00022270957, 2.5428546e-05, -5.8437088e-06, 5.9325118e-07, 0.0, 0.0),
    7: (0.0, 0.0008206216, -0.00021306577, 7.583238e-06, 1.3493144e-06, -1.6414559e-07, 0.0, 0.0),
    10: (-2.6104, -0.0004308121, 7.9029598e-06, -3.6215925e-07, 2.4584758e-08, -8.8575696e-10, 1.4758413e-11, -9.1867045e-14),
    11: (0.0, -0.00034124342, 3.5900227e-06, 6.1282637e-08, -2.8544235e-09, 4.0215487e-11, -2.4978989e-13, 5.702073e-16),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-80.598, 0.95, 1.84666),  # 1
        (133.366, 0.1, None),
        (10.575, 1.997, 1.522),
        (44.062, d4, None),
        (INF, 1.1, None),  # 5
        (46.512, 1.025, 1.522),
        (25.475, 1.417, None),
        (-10.0, 2.2, 1.6779),
        (-5.73, d9, None),
        (-11.959, 1.2, 1.522),  # 10
        (31.186, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-9")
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
