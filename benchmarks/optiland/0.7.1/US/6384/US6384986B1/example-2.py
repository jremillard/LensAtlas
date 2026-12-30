"""Zoom lens, 6 elements, 32.5 to 65 mm, f/4.6 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.22, 9.831635),
    2: (6.04, 19.132541),
    3: (2.25, 41.303658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000141983, 1.49595e-06, 2.36383e-08, 0.0),
    10: (0.0, 6.99867e-05, 3.82348e-07, 5.29087e-09, 3.39176e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.571, 2.3, 1.48749),  # 1
        (56.79, 0.79, None),
        (-22.064, 1.37, 1.834),
        (40.56, 0.64, None),
        (-60.126, 1.75, 1.688931),  # 5
        (-31.198, 1.51, None),
        (26.838, 3.8, 1.48749),
        (-10.92, 0.6, None),
        (INF, d9, None),
        (-31.825, 2.67, 1.73077),  # 10
        (-20.154, 3.71, None),
        (-8.978, 1.4, 1.712995),
        (-47.202, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-2")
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
