"""Zoom lens, 10 elements, 39.00006 to 155.0005 mm, f/5.07 to 12.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d18
    1: (2.39713, 12.68411, 8.50003),
    2: (13.38809, 6.32098, 28.17824),
    3: (17.71289, 2.5, 68.63072),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.608, 2.6727e-05, -2.0459e-07, 4.8924e-09, -1.7009e-10),
    12: (-3.9144, 5.621e-05, 1.9143e-07, -1.557e-09, 1.8313e-11),
}  # fmt: skip


def rows(d4, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-41.7856, 1.2, 1.84666),  # 1
        (-71.0649, 0.2, None),
        (27.0469, 3.0355, 1.497),
        (-100.2, d4, None),
        (-19.5893, 1.2226, 1.834),  # 5
        (10.2509, 3.8546, 1.74077),
        (-34.7172, 0.5546, None),
        (INF, 3.7692, None),
        (17.773, 2.3607, 1.80809),
        (11.2606, 4.4446, 1.48749),  # 10
        (-15.4109, d11, None),
        (-46.7644, 0.25, 1.52288),
        (-84.1095, 1.0, 1.804),
        (74.4998, 0.2, None),
        (43.7443, 2.7938, 1.80809),  # 15
        (-280.1664, 4.771, None),
        (-12.8051, 1.5, 1.72916),
        (-152.0771, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-7")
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
