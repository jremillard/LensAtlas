"""Zoom lens, 8 elements, 2.5 to 7.42 mm, f/1.33 to 1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d6, d7, d11, d16, d18
    1: (26.1, 7.84, 0.76, 2.77, 1.26799),
    2: (9.09, 5.35, 0.97, 5.06, 1.25742),
    3: (3.28, 1.7, 1.41, 8.27, 1.26483),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.98534, -0.000144234, -2.9776e-07, -9.3598e-09),
}  # fmt: skip


def rows(d6, d7, d11, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (30.105, 1.4, 1.883),  # 1
        (9.304, 8.25, None),
        (-33.876, 0.87, 1.6968),
        (17.481, 1.02, None),
        (18.552, 2.19, 1.95906),  # 5
        (45.536, d6, None),
        (INF, d7, None),
        (21.416, 2.4, 1.6935),
        (103.258, 0.4, None),
        (15.438, 3.8, 1.59282),  # 10
        (-21.319, d11, None),
        (17.344, 2.78, 1.883),
        (-15.471, 0.7, 1.76182),
        (6.519, 2.78, None),
        (11.304, 2.2, 1.59282),  # 15
        (-44.287, d16, None),
        (INF, 2.0, 1.52),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928794B2/table-3")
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
