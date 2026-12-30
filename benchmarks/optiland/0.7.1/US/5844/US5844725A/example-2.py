"""Zoom lens, 8 elements, 28.95 to 68.14 mm, f/5.7 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (11.12, 6.517046),
    2: (5.58, 22.695471),
    3: (2.21, 45.853097),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001776, 1.568e-06, 1.28e-08),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (72.55, 1.5, 1.6727),  # 1
        (198.34, 1.34, None),
        (-16.84, 1.28, 1.6691),
        (54.83, 2.0, None),
        (47.16, 2.61, 1.48749),  # 5
        (-21.31, 0.19, None),
        (45.95, 0.89, 1.80518),
        (21.81, 3.69, 1.51633),
        (-12.02, 0.7, None),
        (INF, d10, None),  # 10
        (-54.77, 3.9, 1.58144),
        (-13.08, 1.49, None),
        (-12.05, 1.2, 1.713),
        (-55.46, 2.93, None),
        (-15.21, 1.3, 1.713),  # 15
        (-71.79, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844725A/example-2")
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
