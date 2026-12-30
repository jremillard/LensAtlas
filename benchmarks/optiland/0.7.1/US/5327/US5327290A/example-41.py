"""Zoom lens, 4 elements, 29 to 49 mm, f/4.1 to 7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (10.946, 6.592106),
    2: (7.245, 15.530729),
    3: (4.4, 27.140712),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0011, -1.0884e-06, 3.0799e-07, 1.7353e-09),
    2: (-0.63918, 0.00024372, -4.1879e-07, 1.6047e-07),
    5: (-3.2153, 9.6871e-05, 2.2152e-07, 4.7779e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-36.285, 2.9, 1.84666),  # 1
        (-169.157, 2.0, None),
        (381.781, 5.8, 1.5168),
        (-9.224, d4, None),
        (-74.315, 2.8, 1.4914),  # 5
        (-75.238, 6.4, None),
        (-9.686, 1.1, 1.744),
        (-24.664, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-41")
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
