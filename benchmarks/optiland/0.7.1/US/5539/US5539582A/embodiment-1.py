"""Zoom lens, 7 elements, 36.1 to 101.8 mm, f/3.7 to 8.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (19.931, 15.818, 11.088964),
    2: (13.439, 5.604, 38.025751),
    3: (3.2, 3.0, 66.677179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.1494e-05, -7.9914e-08, -4.2363e-10, -5.3532e-13, 2.2474e-14),
    12: (0.0, 1.0053e-05, -1.9089e-08, 4.0223e-10, 5.2816e-12, -3.8351e-14),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (2428.363, 1.5, 1.713),  # 1
        (16.251, 1.6, None),
        (17.906, 4.2, 1.6398),
        (63.604, d4, None),
        (14.696, 5.2, 1.62041),  # 5
        (-124.138, 0.25, None),
        (-649.697, 5.05, 1.84666),
        (13.93, 0.55, None),
        (21.323, 3.77, 1.68893),
        (-42.124, 1.0, None),  # 10
        (INF, d11, None),
        (-58.12, 3.4, 1.5834),
        (-19.853, 3.1, None),
        (-15.334, 1.5, 1.6968),
        (-724.029, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/embodiment-1")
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
