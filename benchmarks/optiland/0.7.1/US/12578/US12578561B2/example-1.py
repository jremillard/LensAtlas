"""Zoom lens, 17 elements, 14.4 to 23.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.72  # no value depends on it

POSITIONS = {  # d8, d10, d13, d31
    1: (1.6, 17.64, 11.32, 21.139906),
    2: (1.41, 7.99, 9.18, 26.390669),
    3: (1.29, 4.4, 8.09, 29.260867),
    4: (0.35, 1.5, 5.95, 34.119095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.2e-05, -1.77e-08, 1.69e-11, -8.86e-15, 1.98e-18),
    2: (-1.0, 7.01e-06, 2.78e-08, 3.97e-11, -5.16e-13, 6.21e-16),
    4: (0.363, 1.35e-05, -1.71e-09, 5.11e-11, 3.88e-13, 1.19e-18),
    30: (0.0, -2.05e-05, -5.87e-08, 3e-10, -3.42e-12, 7.38e-15),
}  # fmt: skip


def rows(d8, d10, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (577.31, 3.0, 1.58887),  # 1
        (16.5, 11.57, None),
        (50.25, 2.0, 1.82098),
        (27.05, 12.09, None),
        (-43.22, 1.5, 1.49782),  # 5
        (58.13, 0.2, None),
        (39.37, 5.42, 1.673),
        (1346.43, d8, None),
        (8106.07, 3.06, 1.66382),
        (-101.81, d10, None),  # 10
        (38.33, 2.3, 1.963),
        (20.48, 5.15, 1.64769),
        (291.48, d13, None),
        (23.67, 1.2, 1.84666),
        (17.23, 5.92, 1.5168),  # 15
        (505.08, 1.12, None),
        (INF, 2.83, None),
        (-50.94, 1.2, 1.95375),
        (23.48, 5.62, 1.84666),
        (-62.85, 0.4, None),  # 20
        (INF, -0.3, None),
        (24.3, 6.05, 1.49782),
        (-54.67, 0.2, None),
        (50.54, 1.2, 1.83481),
        (17.41, 4.82, 1.49782),  # 25
        (120.47, 0.2, None),
        (32.87, 6.32, 1.49782),
        (-19.7, 1.2, 1.83481),
        (82.19, 5.21, None),
        (-59.71, 3.5, 1.860999),  # 30
        (-59.99, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12578561B2/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
