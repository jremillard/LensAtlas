"""Zoom lens, 7 elements, 28.97 to 96.5 mm, f/5.8 to 12. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d14
    1: (4.2, 9.81, 6.867195),
    2: (10.65, 5.25, 22.5097),
    3: (15.04, 2.3, 49.95579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00015082, -1.9799e-06, 8.0553e-08, -7.0926e-09),
    11: (-1.0728, 7.487e-05, 3.7173e-07, -3.8027e-09, 4.3625e-11),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-39.0, 1.18, 1.80518),  # 1
        (-103.1705, 0.15, None),
        (22.2787, 2.7126, 1.51823),
        (-108.8075, d4, None),
        (INF, 1.2, None),  # 5
        (-13.03, 1.8, 1.8061),
        (-325.7145, 4.25, 1.56732),
        (-13.1713, 0.2165, None),
        (52.6735, 2.9578, 1.48749),
        (-13.2575, d10, None),  # 10
        (-26.75, 2.2, 1.52542),
        (-29.5301, 3.5002, None),
        (-11.3172, 1.55, 1.804),
        (-92.1889, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-5")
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
