"""Zoom lens, 11 elements, 28.8 to 101.83 mm, f/4.3 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d10, d16, d22
    1: (1.62, 11.85, 2.46, 7.98, 8.716298),
    2: (2.35, 7.3, 5.63, 3.33, 27.03516),
    3: (1.62, 0.74, 10.26, 0.66, 54.16115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (4.3216, -0.000127119, -1.16606e-06, -1.11319e-08),
    15: (1.27796, 1.28096e-05, 3.36944e-07, 2.31897e-10),
}  # fmt: skip


def rows(d2, d6, d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-581.199, 2.5, 1.620041),  # 1
        (-66.069, d2, None),
        (-35.436, 1.2, 1.772499),
        (34.543, 0.73, None),
        (37.396, 2.5, 1.84666),  # 5
        (305.468, d6, None),
        (18.621, 1.0, 1.84666),
        (12.655, 3.7, 1.48749),
        (-30.834, 0.8, None),
        (INF, d10, None),  # 10
        (-24.37, 1.0, 1.805181),
        (-47.651, 0.3, None),
        (-27.132, 6.11, 1.568832),
        (-11.667, 0.3, None),
        (-20.135, 2.4, 1.583126),  # 15
        (-14.01, d16, None),
        (-33.117, 2.8, 1.761821),
        (-18.472, 0.44, None),
        (-34.054, 1.3, 1.804),
        (-290.703, 4.61, None),  # 20
        (-14.115, 1.5, 1.712995),
        (217.933, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-30")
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
