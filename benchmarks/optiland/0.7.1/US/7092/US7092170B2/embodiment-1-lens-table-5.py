"""Zoom lens, 6 elements, 8.068 to 23.274 mm, f/2.9 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.78, 7.45, 3.29),
    2: (8.34, 14.41, 2.34),
    3: (1.54, 23.06, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.224, 0.000115285, 8.39751e-07, -2.79967e-08, 3.18923e-10),
    6: (-0.726, -0.000347679, -2.49225e-05, 6.50686e-07, -7.77039e-08),
    7: (1.958, -0.000135093, -2.32879e-05, 2.62867e-07, -4.12333e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 1.5, 1.77377),  # 1
        (8.155, 3.36, None),
        (15.204, 1.65, 1.84666),
        (38.711, d4, None),
        (INF, 0.8, None),  # 5
        (8.232, 2.99, 1.51633),
        (-15.571, 0.1, None),
        (9.472, 2.09, 1.6968),
        (-50.0, 1.0, 1.68893),
        (4.569, d10, None),  # 10
        (40.201, 2.5, 1.76802),
        (-33.383, d12, None),
        (INF, 0.95, 1.54771),
        (INF, 0.55, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.9, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092170B2/embodiment-1-lens-table-5")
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
