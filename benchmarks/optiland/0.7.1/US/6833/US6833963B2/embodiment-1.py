"""Zoom lens, 10 elements, 39 to 216 mm, f/5.8 to 13.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d16
    1: (2.5, 4.67, 13.37, 9.358128),
    2: (13.15, 1.5, 7.01, 35.179147),
    3: (17.46, 0.67, 2.7, 103.924797),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.566e-05, 1.2786e-08, 0.0),
    12: (0.0, 7.8841e-05, 1.6927e-07, 2.8749e-09),
}  # fmt: skip


def rows(d5, d8, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-26.05, 1.0, 1.69912),  # 1
        (100.0, 2.63, 1.8467),
        (-46.344, 0.1, None),
        (62.475, 3.0, 1.497),
        (-47.854, d5, None),  # 5
        (-30.848, 1.2, 1.83481),
        (16.705, 4.8, 1.84666),
        (94.817, d8, None),
        (13.544, 1.4, 1.84666),
        (9.324, 6.22, 1.58636),  # 10
        (-29.98, d11, None),
        (-110.471, 2.8, 1.58547),
        (-29.129, 4.14, None),
        (-9.916, 1.0, 1.74038),
        (200.0, 2.1, 1.84666),  # 15
        (-234.464, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833963B2/embodiment-1")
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
