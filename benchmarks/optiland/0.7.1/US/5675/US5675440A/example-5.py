"""Zoom lens, 7 elements, 39.23 to 76.77 mm, f/4.64 to 6.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.063, 7.202649),
    2: (8.906, 22.864746),
    3: (3.796, 44.748816),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 4.19995e-06, -2.82002e-08, 3.25083e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (18.8827, 2.6, 1.712995),  # 1
        (73.1426, 1.5, None),
        (-22.9152, 1.02, 1.834),
        (33.7761, 2.15, None),
        (152.7442, 5.3, 1.583126),  # 5
        (-19.4743, 0.15, None),
        (64.1264, 2.61, 1.52542),
        (-34.7668, d8, None),
        (-354.7373, 3.1, 1.531717),
        (-22.9722, 0.9, None),  # 10
        (-49.5803, 1.26, 1.772499),
        (130.0028, 5.0, None),
        (-14.6559, 1.62, 1.729157),
        (-46.218, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5675440A/example-5")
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
