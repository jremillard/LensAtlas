"""Zoom lens, 7 elements, 3.968 to 11.11 mm, f/3.02 to 5.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d8, d14
    1: (1.1, 7.2, 1.5),
    2: (2.747, 2.411, 4.643),
    3: (1.155, 1.052, 7.594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.385885, 4.092968e-05, 1.432691e-05, 0.0, 0.0),
    2: (0.3187257, -0.0001432532, 2.742424e-05, 0.0, 0.0),
    5: (-745.2501, 0.0001374952, -1.63913e-05, -7.964808e-06, 4.193447e-07),
    6: (36.10333, -0.0004387079, 9.202254e-05, 0.0, 0.0),
    10: (-0.5980257, 0.0006699893, 3.535932e-05, 0.0, 0.0),
    11: (14.27255, -0.0004948741, -1.816462e-05, 2.092921e-05, 9.623156e-06),
    14: (1.555918, 0.003638314, 0.0007979062, -9.953868e-05, -0.0002406644),
    15: (11.45594, 0.0009439475, 0.001779935, 0.0, 0.0),
    16: (-35.48695, -0.006780052, 0.001898977, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (14.415, 0.7, 1.5247),  # 1
        (5.9, 1.85, None),
        (INF, 5.7, 1.84666),
        (INF, d4, None),
        (68.51, 1.0, 1.585),  # 5
        (-23.782, 0.3, None),
        (-6.822, 0.5, 1.618),
        (40.248, d8, None),
        (INF, 0.1, None),
        (3.866, 1.1, 1.5247),  # 10
        (-17.947, 0.2, None),
        (4.577, 1.2, 1.744),
        (50.024, 0.55, 1.80486),
        (3.568, d14, None),
        (-9.402, 0.9, 1.5247),  # 15
        (-8.246, 0.32, None),
        (INF, 0.64, 1.51633),
        (INF, 3.8802, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8711488B2/example-6")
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
