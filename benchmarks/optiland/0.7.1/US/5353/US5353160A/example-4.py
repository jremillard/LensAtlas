"""Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 6.81. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9
    1: (3.426, 9.174, 10.872309),
    2: (6.976, 5.624, 16.588444),
    3: (10.286, 2.314, 23.230528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.3106e-06, -1.3478e-09, -2.8637e-10, 0.0),
    7: (0.0, 5.6674e-05, -1.054e-07, -1.3935e-08, 2.6816e-10),
    9: (0.0, -8.4157e-05, 3.8696e-07, -1.3958e-09, 0.0),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (13.668, 1.0, 1.84666),  # 1
        (10.968, 0.5, None),
        (11.047, 3.8, 1.51728),
        (44.421, d4, None),
        (INF, 6.3, None),  # 5
        (-56.904, 4.3, 1.72916),
        (-19.706, d7, None),
        (-12.253, 1.5, 1.617),
        (-73.96, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353160A/example-4")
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
