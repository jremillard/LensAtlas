"""Zoom projection lens, 12 elements, 15.94 to 30.88 mm, f/2.29 to 3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d19, d23
    1: (24.85, 34.0, 0.4963455),
    2: (8.39, 47.73, 0.5100716),
    3: (1.05, 59.62, 0.5155086),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-12.8615, 5.04453e-05, -7.94271e-08, 4.98814e-10, -1.33664e-12, 3.21861e-15),
    14: (-35.0154, 2.62467e-05, 4.55817e-08, -3.63834e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (48.788, 2.0, 1.80139),  # 1
        (13.282, 5.31, None),
        (-76.551, 2.73, 1.8061),
        (82.92, 4.56, 1.75211),
        (-45.813, 4.36, None),  # 5
        (-14.253, 5.5, 1.8042),
        (-34.856, 0.2, None),
        (478.121, 2.65, 1.801),
        (-59.611, d9, None),
        (27.38, 5.49, 1.56907),  # 10
        (-90.092, 8.31, None),
        (-32.07, 1.0, 1.8042),
        (36.112, 3.7, 1.58313),
        (-93.385, 0.2, None),
        (38.028, 7.2, 1.497),  # 15
        (-24.639, 4.69, None),
        (-319.844, 1.2, 1.8042),
        (21.19, 8.28, 1.48749),
        (-30.912, d19, None),
        (-100.0, 3.0, 1.7495),  # 20
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545581B2/table-6")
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
