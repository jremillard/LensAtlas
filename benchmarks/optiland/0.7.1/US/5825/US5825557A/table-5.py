"""Zoom lens, 8 elements, 36 to 101.96 mm, f/3.8 to 10.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (15.2, 10.61),
    2: (9.8, 26.24),
    3: (4.3, 71.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (47.184, 0.00017662, 2.2948e-07, 1.7346e-08, -2.4432e-10),
    10: (-141891.0, 0.0001112, 1.3896e-06, -2.5173e-08, 2.1179e-10),
    11: (3.83576, 1.9922e-05, 8.387e-08, -1.1496e-08, 5.8056e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-19.335, 1.68, 1.62041),  # 1
        (38.336, 1.38, None),
        (13.375, 4.16, 1.48749),
        (-14.742, 1.18, 1.80236),
        (626.493, 0.49, None),  # 5
        (47.611, 2.02, 1.49023),
        (-73.366, 0.1, None),
        (45.184, 3.6, 1.48749),
        (-14.488, d9, None),
        (-978.783, 1.4, 1.49023),  # 10
        (22.706, 0.2, None),
        (18.825, 4.268, 1.5927),
        (-49.343, 2.6485, None),
        (-11.781, 1.3, 1.806),
        (1570.958, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5825557A/table-5")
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
print(json.dumps(out))
