"""Zoom lens, 13 elements, 11.3 to 64.41 mm, f/1.4 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.56  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d26
    1: (2.93, 13.63, 15.94, 2.0, 9.847831),
    2: (28.23, 4.9, 6.37, 11.53, 9.850154),
    3: (32.62, 1.1, 2.33, 15.61, 9.854813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.29e-07, -4.95e-10, 3.43e-12, -4.85e-15),
    13: (0.0, -2.61e-05, -2.03e-08, -9.06e-11, 2.77e-12),
    14: (0.0, 7.51e-06, -4.05e-08, 8.11e-10, 3.7e-13),
}  # fmt: skip


def rows(d6, d11, d12, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (1315.397, 2.5, 1.5835),  # 1
        (38.73, 0.53, None),
        (41.132, 7.55, 1.4903),
        (-75.526, 0.15, None),
        (32.78, 3.78, 1.60311),  # 5
        (81.782, d6, None),
        (196.595, 1.2, 1.7725),
        (17.06, 4.88, None),
        (-18.03, 1.0, 1.6968),
        (38.724, 2.28, 1.84666),  # 10
        (-65.655, d11, None),
        (INF, d12, None),
        (52.234, 3.63, 1.4903),
        (-47.733, 0.15, None),
        (27.741, 5.36, 1.60311),  # 15
        (-32.583, 0.15, None),
        (462.462, 1.0, 1.5835),
        (24.819, d18, None),
        (14.309, 5.07, 1.62299),
        (37.46, 2.43, None),  # 20
        (1783.876, 2.0, 1.84666),
        (12.141, 5.09, None),
        (-1426.705, 3.86, 1.6968),
        (-35.149, 0.2, None),
        (21.612, 2.48, 1.7725),  # 25
        (-149.796, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4712883A/example-2")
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
