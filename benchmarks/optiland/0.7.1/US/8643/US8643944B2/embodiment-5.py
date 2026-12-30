"""Infrared zoom lens, 4 elements, 14.03 to 39.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (7.031, 25.682, 14.922, 1.538, 17.992),
    2: (20.72, 11.992, 14.925, 1.536, 17.992),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-100.0105, 1.50195e-06, -8.31787e-10),
    3: (100.0613, -1.39398e-05, 2.43275e-07),
    4: (-24.7708, -1.21623e-05, 2.17607e-07),
    5: (-8.8898, 2.41128e-05, -4.47147e-07),
    6: (-2.7871, -3.65234e-05, -2.84591e-07),
    8: (100.0822, 2.87785e-06, -1.85662e-08),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (206.6764, d2, None),
        (-121.4551, 2.0, 4.0032),
        (55.3578, d4, None),
        (25.9574, 3.0, 4.0032),  # 5
        (32.1012, d6, None),
        (49.0, 3.0, 4.0032),
        (130.7745, d8, None),
        (INF, 1.0, 4.0032),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
