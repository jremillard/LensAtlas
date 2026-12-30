"""Zoom lens, 7 elements, 17.85 to 44.18 mm, f/3.56 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.89  # no value depends on it

POSITIONS = {  # d6, d15
    1: (39.26, 29.98),
    2: (19.74, 39.03),
    3: (3.9, 57.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.06, 5.62956e-05, -1.74033e-07, 2.70187e-10),
    4: (-0.433, 4.68598e-05, -1.94817e-07, -4.61179e-10),
    15: (-0.325, 5.46162e-05, 1.70528e-07, 3.21557e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (76.207, 1.8, 1.58913),  # 1
        (14.792, 4.95, None),
        (53.628, 2.4, 1.52542),
        (18.49, 5.21, None),
        (22.802, 3.75, 1.6727),  # 5
        (49.181, d6, None),
        (INF, 1.0, None),
        (22.294, 4.03, 1.65844),
        (-481.314, 5.22, None),
        (-34.674, 2.25, 1.76182),  # 10
        (73.003, 0.5, None),
        (23.85, 3.94, 1.48749),
        (-41.25, 4.61, None),
        (-66.092, 2.5, 1.52542),
        (-52.926, d15, None),  # 15
        (INF, 0.62, 1.51633),
        (INF, 1.21, None),
        (INF, 0.45, 1.542),
        (INF, 2.8, 1.54424),
        (INF, 0.15, None),  # 20
        (INF, 0.76, 1.5231),
        (INF, 1.06, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242533B2/example-2")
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
