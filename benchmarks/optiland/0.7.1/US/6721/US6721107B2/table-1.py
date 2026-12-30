"""Zoom lens, 6 elements, 28.5 to 118 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (2.95, 10.97, 8.010668),
    2: (2.95, 5.27, 28.024935),
    3: (0.3, 4.9, 39.933763),
    4: (0.3, 2.9, 69.075369),
    5: (0.3, 2.45, 80.144773),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 7.183e-05, -2e-07, 2.5e-09),
    8: (0.0, 7.15e-05, -2.441e-07, 9.119e-09),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-17.856, 3.05, 1.72916),  # 1
        (-81.174, d2, None),
        (16.69, 5.02, 1.48749),
        (-10.275, 1.5, 1.801),
        (-68.124, 0.25, None),  # 5
        (51.374, 3.1, 1.7275),
        (-16.848, d7, None),
        (-79.908, 2.57, 1.58547),
        (-25.802, 4.59, None),
        (-9.951, 1.4, 1.804),  # 10
        (-114.02, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721107B2/table-1")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
