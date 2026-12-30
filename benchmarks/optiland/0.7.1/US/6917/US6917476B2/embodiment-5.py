"""Zoom lens, 5 elements, 5.7 to 14.3 mm, f/2.7 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (10.38, 3.14, 2.696344),
    2: (5.47, 6.99, 2.696084),
    3: (2.33, 13.17, 2.694351),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00083561, 2.2557e-05, -7.8955e-07),
    4: (0.0, -0.0016518, 3.8674e-05, -2.4551e-06),
    6: (0.0, -0.0012186, -1.5219e-05, 0.0),
    7: (0.0, 0.00082006, 2.0843e-05, 0.0),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.171, 0.9, 1.7725),  # 1
        (4.553, 1.7, None),
        (8.879, 1.6, 1.84666),
        (13.209, d4, None),
        (INF, 0.67, None),  # 5
        (4.433, 2.0, 1.6935),
        (-18.477, 0.2, None),
        (7.137, 1.0, 1.92286),
        (3.193, d9, None),
        (75.707, 2.0, 1.58913),  # 10
        (-10.659, 0.8, None),
        (INF, 1.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917476B2/embodiment-5")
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
