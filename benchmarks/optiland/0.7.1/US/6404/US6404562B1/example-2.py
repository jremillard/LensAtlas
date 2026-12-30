"""Zoom lens, 5 elements, 36.01 to 68.2 mm, f/5.28 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.02, 7.84713),
    2: (6.84, 21.533461),
    3: (3.3, 39.246308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.7913, -8.9498e-05, -9.3542e-07, -8.81e-09, -9.37359e-11, 0.0),
    2: (9.0873, -8.1944e-05, -1.8885e-06, 1.0263e-08, -1.4367e-10, 0.0),
    4: (2.663, 1.944e-06, 1.3766e-06, -2.6583e-08, -7.0074e-11, 0.0),
    7: (150.85, 0.00013695, 1.7691e-06, -1.7411e-08, 2.0501e-10, -2.0516e-13),
    8: (-1035.1, -9.1505e-06, 2.5656e-06, -2.458e-08, 1.4796e-10, 7.2149e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (16.543, 2.3, 1.497),  # 1
        (29.724, 0.5, None),
        (42.874, 1.5, 1.583),
        (15.582, 8.41, None),
        (40.583, 2.2, 1.48749),  # 5
        (-14.031, d6, None),
        (-110.943, 2.2, 1.497),
        (-112.992, 6.01, None),
        (-9.884, 1.5, 1.72),
        (-22.579, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-2")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
