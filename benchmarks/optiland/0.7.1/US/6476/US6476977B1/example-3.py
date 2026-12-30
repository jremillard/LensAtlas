"""Zoom lens for video cameras, 11 elements, 3.6 to 80.71 mm, f/1.65 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d13, d18, d24
    1: (0.7, 20.25, 9.38, 3.24836),
    2: (12.01, 8.94, 4.63, 7.999732),
    3: (19.24, 1.71, 11.08, 1.538191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-6.52138, 0.00121271, -4.2118e-05, 1.11887e-06, -1.54763e-08),
    16: (5.27945, 0.000341134, -1.34825e-05, 4.83845e-07, -9.2598e-09),
}  # fmt: skip


def rows(d5, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (43.059, 1.1, 1.84666),  # 1
        (20.318, 4.9, 1.696797),
        (1136.271, 0.15, None),
        (20.78, 2.6, 1.772499),
        (52.098, d5, None),  # 5
        (19.891, 0.7, 1.882997),
        (4.609, 2.87, None),
        (-13.845, 0.6, 1.834807),
        (26.613, 0.18, None),
        (8.844, 2.6, 1.84666),  # 10
        (-13.814, 0.21, None),
        (-9.521, 0.6, 1.804),
        (22.786, d13, None),
        (INF, 0.7, None),
        (8.453, 3.8, 1.583126),  # 15
        (-23.391, 0.15, None),
        (11.324, 0.7, 1.84666),
        (7.102, d18, None),
        (12.394, 3.0, 1.51633),
        (-6.814, 0.6, 1.805181),  # 20
        (-12.304, 2.71, None),
        (INF, 4.0, 1.51633),
        (INF, 0.0, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476977B1/example-3")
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
