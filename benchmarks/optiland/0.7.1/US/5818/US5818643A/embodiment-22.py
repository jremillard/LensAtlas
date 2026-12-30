"""Optical disc objective with movable collimator, 3 elements, NA 0.606. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 4
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d6, d7
    1: (7.42, 2.026, 0.5),
    2: (6.45, 2.022, 0.6),
    3: (5.56, 2.007, 0.7),
    4: (1.11, 1.871, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    5: (-0.798962, 0.00149179, 1.91505e-05, -1.69235e-06, -5.72618e-08, -3.85959e-09, -1.41481e-09, -4.57411e-10, -1.12038e-10),
    6: (-21.9588, 0.000320305, -1.75942e-05, -1.73427e-05, -3.39889e-06, -3.79829e-07, 2.69263e-08, 1.33962e-08, 7.53364e-11),
}  # fmt: skip


def rows(d2, d6, d7):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (22.0, 2.0, 1.82793),  # 1
        (-958.33, d2, None),
        (-60.0, 1.5, 1.82793),
        (18.312, 5.0, None),
        (2.7, 3.7, 1.49936),  # 5
        (-5.702, d6, None),
        (INF, d7, 1.57747),
        (INF, 0.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818643A/embodiment-22")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
