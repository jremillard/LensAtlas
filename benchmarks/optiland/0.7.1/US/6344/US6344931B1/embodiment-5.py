"""Zoom lens, 8 elements, 8.5 to 25 mm, f/2.6 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d7, d15, d17
    1: (2.0, 23.51, 4.92, 0.000455),
    2: (10.46, 11.31, 8.65, 0.007335),
    3: (12.38, 1.99, 16.05, 0.009158),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.497e-05, -1.022e-07, 0.0),
    14: (0.0, -0.0001051, 1.053e-05, -5.34e-08),
    15: (0.0, 8.322e-05, 1.213e-05, 0.0),
}  # fmt: skip


def rows(d2, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (47.333, 3.88, 1.48749),  # 1
        (INF, d2, None),
        (30.85, 1.2, 1.883),
        (9.204, 6.69, None),
        (-33.783, 1.0, 1.54814),  # 5
        (10.269, 3.82, 1.72825),
        (226.589, d7, None),
        (INF, 1.0, None),
        (15.33, 2.34, 1.6516),
        (-91.099, 0.1, None),  # 10
        (9.391, 3.01, 1.48749),
        (35.534, 1.84, 1.84666),
        (9.347, 1.9, None),
        (48.659, 1.79, 1.58913),
        (-32.597, d15, None),  # 15
        (INF, 15.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344931B1/embodiment-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
