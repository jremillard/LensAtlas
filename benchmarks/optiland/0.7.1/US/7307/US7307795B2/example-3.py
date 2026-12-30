"""Zoom lens, 6 elements, 6 to 17.82 mm, f/2.65 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (8.72, 3.91, 2.38, 1.005654),
    2: (1.54, 13.71, 0.94, 0.99272),
    3: (0.72, 16.19, 0.82, 0.990074),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00047213, 1.36909e-05, -1.60809e-07),
    2: (-1.30721, 0.00137255, 1.84274e-05, 1.09018e-06),
    6: (-0.329927, -3.17633e-05, -1.88218e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (12.441, 1.2, 1.882997),  # 1
        (3.777, 1.3, None),
        (5.769, 1.8, 1.84666),
        (9.5, d4, None),
        (INF, -0.45, None),  # 5
        (3.917, 1.8, 1.882997),
        (102.584, 0.6, 1.805181),
        (3.188, 0.6, None),
        (11.097, 1.2, 1.696797),
        (-15.021, d10, None),  # 10
        (19.734, 1.3, 1.696797),
        (-56.534, d12, None),
        (INF, 1.9, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7307795B2/example-3")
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
