"""Camera lens, 8 elements, 5.99 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # object distance, d7, d13, d15
    1: (INF, 4.19, 3.45, 5.37),
    2: (300.0, 4.03, 3.58, 5.4),
    3: (125.0, 3.84, 3.68, 5.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 8.44238e-05, -1.00402e-05, 2.96784e-07, -1.02358e-08),
    6: (0.0, 3.19453e-05, -1.90098e-06, 1.5952e-07, -4.45055e-09),
    14: (-26.92849, -1.76448e-05, -8.17352e-06, 6.90928e-08, -1.17272e-09),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (35.082, 1.2, 1.43875),  # 1
        (6.7, 2.0, None),
        (11.715, 1.2, 1.51633),
        (5.0, 10.95, None),
        (17.371, 1.65, 1.6935),  # 5
        (-33.957, 3.81, None),
        (INF, d7, None),
        (27.431, 2.24, 1.43875),
        (-9.0, 1.0, 1.71736),
        (-18.032, 0.2, None),  # 10
        (20.912, 1.0, 1.71736),
        (8.886, 2.34, 1.603),
        (-82.844, d13, None),
        (21.208, 1.25, 1.51633),
        (132.896, d15, None),  # 15
        (INF, 1.24, 1.5),
        (INF, 0.899901, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869143B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
