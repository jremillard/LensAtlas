"""Zoom lens, 11 elements, 4.56 to 113.66 mm, f/2.67 to 7.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d23
    1: (0.27, 22.18, 2.12, 2.12, 6.46),
    2: (11.78, 7.83, 10.42, 4.86, 4.21),
    3: (21.3, 0.1, 12.61, 12.57, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -2.08123e-05, -3.05414e-08, 0.0),
    5: (0.0, -2.31823e-06, 8.57958e-08, 0.0),
    8: (0.0, 9.29998e-05, 1.48758e-06, 0.0),
    13: (0.0, -0.000195212, -3.30607e-06, 6.34341e-08),
    14: (0.0, 0.000124066, -2.21634e-06, 1.70957e-07),
    22: (0.0, -0.000438005, 1.28908e-05, 0.0),
    23: (0.0, 0.000162365, 1.53461e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (23.15, 0.8, 1.8081),
        (17.932, 0.1, None),
        (14.372, 4.1, 1.497),
        (-139.631, d5, None),  # 5
        (-1627.983, 0.39, 1.883),
        (6.623, 3.03, None),
        (-15.325, 0.4, 1.7432),
        (18.414, 0.09, None),
        (15.353, 1.9, 1.94595),  # 10
        (-91.081, d11, None),
        (INF, 1.0, None),
        (6.731, 2.3, 1.59201),
        (-26.537, 0.1, None),
        (7.961, 1.94, 1.57135),  # 15
        (-14.641, 0.3, 1.91082),
        (5.518, 0.53, None),
        (12.864, 1.4, 1.5311),
        (-20.728, d19, None),
        (-12.751, 0.35, 1.5311),  # 20
        (25.974, d21, None),
        (-422.12, 2.31, 1.5311),
        (-7.273, d23, None),
        (INF, 0.3, 1.51633),
        (INF, 0.4, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 0.53, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9088724B2/example-6")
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
