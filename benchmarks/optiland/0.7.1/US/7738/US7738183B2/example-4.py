"""Zoom lens, 6 elements, 5.9 to 17.031 mm, f/2.83 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.91515, 4.59069, 3.42005, 0.501195),
    2: (4.16319, 10.55465, 2.40568, 0.50185),
    3: (1.00536, 15.84977, 2.06015, 0.50243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0278352, 4.84528e-05, -1.47451e-06, 2.46422e-08, 0.0),
    2: (-1.31983, 0.00119356, 8.14552e-06, -2.46989e-07, 1.47594e-08),
    6: (-0.296087, -6.06186e-05, -1.20269e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.154, 1.3, 1.882997),  # 1
        (4.621, 1.25, None),
        (6.752, 1.95, 1.808095),
        (14.774, d4, None),
        (INF, -0.5, None),  # 5
        (4.295, 1.8, 1.83),
        (12.516, 0.2, None),
        (13.732, 0.5, 1.755199),
        (3.623, 0.63, None),
        (11.763, 1.25, 1.83),  # 10
        (-23.823, d11, None),
        (18.956, 1.3, 1.83),
        (240.413, d13, None),
        (INF, 1.35, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738183B2/example-4")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
print(json.dumps(out))
