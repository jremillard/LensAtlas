"""Zoom lens, 5 elements, 95 to 150 mm, f/8.8 to 13.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11
    1: (13.459, 105.9279),
    2: (6.881, 124.966479),
    3: (1.501, 149.552329),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    10: (0.0, -2.1224e-05, -1.4943e-07, 1.6887e-09, -9.3263e-12, 2.2917e-14, -1.7056e-17, 0.0),
    11: (-1.0, -1.0957e-05, -1.2423e-07, 1.3882e-09, -6.3136e-12, 8.5119e-15, 1.5168e-17, -2.6895e-20),
}  # fmt: skip


def rows(d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-178.959, 1.22, 1.58913),  # 1
        (21.149, 3.5, None),
        (24.15, 4.02, 1.5251),
        (66.279, 3.5, None),
        (INF, d5, None),  # 5
        (40.35, 6.12, 1.48749),
        (-211.119, 0.2, None),
        (61.574, 8.13, 1.5168),
        (-86.966, 5.43, None),
        (51.282, 2.91, 1.5834),  # 10
        (24.437, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5875060A/embodiment-3")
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
