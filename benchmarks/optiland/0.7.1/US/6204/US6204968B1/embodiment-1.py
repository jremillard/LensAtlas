"""Zoom lens, 6 elements, 38.9 to 112.7 mm, f/4.12 to 10.06. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d13
    1: (1.974, 14.277, 8.418566),
    2: (19.858, 1.776, 59.778444),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00017862, 0.0, -1.6659e-06, 0.0, -3.8927e-09, 0.0, 4.49e-11, 0.0, -1.6019e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -0.00013469, 0.0, -1.4553e-06, 0.0, 1.3468e-08, 0.0, -1.1665e-10, 0.0, -1.0306e-12, 0.0, 6.7707e-16, 0.0, 6.0892e-17),
    10: (0.0, -0.00037915, 0.00020239, -4.0425e-05, 4.4402e-06, 7.713e-08, -4.6861e-08, -4.3276e-10, 3.3181e-10, 8.0295e-12, -2.2144e-12, -3.9322e-15, -3.7118e-18, 0.0, 0.0),
    11: (0.0, -0.00031594, 7.2536e-05, -1.1831e-05, -1.8478e-08, 5.4421e-08, 4.4369e-08, -9.114e-09, 1.2688e-10, 5.0618e-11, -1.7558e-13, -2.3579e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-23.134, 1.48, 1.805),  # 1
        (-43.384, 0.691, None),
        (84.476, 3.947, 1.48749),
        (-28.73, d4, None),
        (37.755, 2.862, 1.84506),  # 5
        (29.619, 1.974, None),
        (-37.076, 3.257, 1.5168),
        (-11.74, 2.566, None),
        (INF, d9, None),
        (-93.451, 3.454, 1.5834),  # 10
        (-29.294, 3.651, None),
        (-12.159, 0.987, 1.7885),
        (-98.834, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6204968B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
