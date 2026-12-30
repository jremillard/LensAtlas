"""Zoom lens, 4 elements, 35 to 70 mm, f/5.42 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9
    1: (24.654, 44.4),
    2: (12.199, 54.9),
    3: (3.395, 69.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0049, 4.3429e-06, -1.3506e-10, -2.9536e-11, 0.0),
    2: (0.1585, -5.6237e-06, 3.828e-08, -5.1975e-10, 0.0),
    6: (-0.0535, 2.384e-06, 5.619e-08, 1.583e-09, 7.1618e-12),
    8: (0.6434, -0.00012066, -2.6085e-07, -3.9344e-08, 4.3534e-10),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (163.667, 1.77, 1.695),  # 1
        (16.978, 6.7, None),
        (22.048, 3.0, 1.80518),
        (31.985, d4, None),
        (INF, 1.0, None),  # 5
        (11.995, 10.3, 1.497),
        (-551.568, 2.34, None),
        (-55.111, 2.0, 1.76182),
        (141.75, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-2")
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
