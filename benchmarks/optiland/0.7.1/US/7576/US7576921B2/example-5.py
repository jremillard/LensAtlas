"""Zoom projection lens, 14 elements, 21.8 to 31.9 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d16, d24, d30
    1: (6.67, 30.33, 27.87, 1.7, 0.5, 4.848685),
    2: (6.67, 12.57, 24.05, 10.81, 12.98, 4.846057),
    3: (6.67, 4.0, 17.53, 20.29, 18.58, 4.859695),
    4: (6.9, 29.66, 27.87, 1.7, 0.5, 4.851306),
    5: (6.42, 31.06, 27.87, 1.7, 0.5, 4.852923),
    6: (6.9, 3.32, 17.53, 20.29, 18.58, 4.869805),
    7: (6.42, 4.73, 17.53, 20.29, 18.58, 4.86878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.927e-05, -1.468e-07, 3.81e-10, -4.464e-13, 1.105e-16),
    4: (0.0, 4.362e-05, -1.44e-07, 2.205e-10, 2.38e-13, -1.353e-15),
}  # fmt: skip


def rows(d6, d8, d10, d16, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (35.847, 2.32, 1.805),  # 1
        (20.53, 7.06, None),
        (283.819, 3.16, 1.529),
        (41.975, 10.93, None),
        (-25.721, 1.99, 1.487),  # 5
        (-365.063, d6, None),
        (-356.435, 5.46, 1.834),
        (-46.567, d8, None),
        (53.451, 4.3, 1.834),
        (-1350.928, d10, None),  # 10
        (124.166, 5.08, 1.487),
        (-23.86, 1.5, 1.772),
        (-196.907, 2.03, None),
        (-37.103, 2.23, 1.772),
        (-27.752, 0.5, None),  # 15
        (INF, d16, None),
        (-84.481, 1.1, 1.698),
        (21.035, 6.42, 1.487),
        (-36.463, 2.44, None),
        (-21.176, 1.4, 1.834),  # 20
        (99.485, 6.47, 1.487),
        (-30.133, 0.71, None),
        (163.023, 8.81, 1.496),
        (-29.998, d24, None),
        (83.7, 4.02, 1.805),  # 25
        (-278.349, 1.5, None),
        (INF, 32.76, 1.516),
        (INF, 5.0, None),
        (INF, 21.0, 1.672),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576921B2/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
