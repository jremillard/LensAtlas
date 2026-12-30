"""Zoom lens, 17 elements, 18.7 to 188 mm, f/3.64 to 6.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.94  # no value depends on it

POSITIONS = {  # d5, d13, d19, d32
    1: (1.0, 24.8, 1.5, 38.681313),
    2: (36.0, 8.7, 1.9, 71.408454),
    3: (56.8, 1.0, 3.7, 93.644567),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-43.8927, 6.52e-05, -4.25e-07, 2.51e-09, -9.91e-12, 1.83e-14),
    28: (-8.2004, -7.79e-05, 4.39e-07, -4.25e-09, 3.18e-11, -1.36e-13),
}  # fmt: skip


def rows(d5, d13, d19, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (133.265, 1.4, 1.834),  # 1
        (63.25833, 9.2, 1.49782),
        (-305.56559, 0.12, None),
        (58.40597, 6.4, 1.49782),
        (444.97253, d5, None),  # 5
        (45.03974, 1.2, 1.77377),
        (11.11015, 6.4, None),
        (-24.09331, 1.0, 1.883),
        (68.33997, 0.15, None),
        (31.75544, 4.22, 1.84666),  # 10
        (-28.74651, 1.05, None),
        (-17.39728, 1.0, 1.804),
        (-38.14366, d13, None),
        (INF, 1.63, None),
        (26.85327, 3.18, 1.49782),  # 15
        (-48.92537, 0.12, None),
        (28.73946, 4.26, 1.49782),
        (-24.20835, 0.9, 1.80518),
        (-150.19371, d19, None),
        (-200.0, 0.8, 1.741),  # 20
        (19.52804, 2.5, 1.80518),
        (66.76603, 2.0, None),
        (-500.0, 0.8, 1.72916),
        (68.99538, 1.2, None),
        (184.90012, 1.9, 1.5168),  # 25
        (-57.41433, 2.3, None),
        (-29.69333, 3.0, 1.49697),
        (-23.59223, 0.08, None),
        (52.67285, 4.25, 1.48749),
        (-20.13027, 1.4, None),  # 30
        (-15.95804, 1.63, 1.834),
        (-35.63406, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9519155B2/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
