"""Zoom lens, 8 elements, 8.5 to 21 mm, f/2.8 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18
    1: (2.0, 15.98, 3.43, 0.008317),
    2: (6.1, 7.72, 7.6, 0.003942),
    3: (4.81, 2.0, 14.6, 0.008726),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -9.841e-05, -1.984e-07, -3.64e-09),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (56.86, 3.0, 1.48749),  # 1
        (INF, d2, None),
        (21.285, 1.2, 1.7725),
        (7.768, 5.61, None),
        (-59.976, 1.0, 1.816),  # 5
        (17.5, 0.83, None),
        (14.434, 2.21, 1.84666),
        (51.581, d8, None),
        (INF, 1.0, None),
        (15.595, 2.36, 1.58913),  # 10
        (-24.261, 0.19, None),
        (9.692, 2.96, 1.48749),
        (28.962, 2.61, 1.84666),
        (7.483, 1.76, None),
        (39.912, 1.88, 1.58913),  # 15
        (-19.385, d16, None),
        (INF, 15.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344931B1/embodiment-4")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
