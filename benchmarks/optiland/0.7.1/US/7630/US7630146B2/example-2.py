"""Zoom lens, 6 elements, 6.8 to 19.6 mm, f/4.07 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d10
    1: (19.76, 10.44),
    2: (5.72, 14.82),
    3: (1.59, 18.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000589517, -7.97026e-06, 1.07863e-07, -7.51442e-10),
    3: (0.0, 0.000311742, 0.0, 0.0, 0.0),
    5: (0.0, -0.00100466, -0.000232696, 3.58215e-05, -2.14951e-06),
    7: (0.0, -0.00449538, -0.00206695, 0.000498497, -6.83344e-05),
    10: (0.0, -0.000581625, 8.83885e-05, -1.84184e-05, 0.0),
}  # fmt: skip


def rows(d3, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-14.506, 0.5, 1.497),  # 1
        (10.856, 1.15, 1.84666),
        (15.277, d3, None),
        (INF, -0.04, None),
        (5.072, 1.6, 1.72916),  # 5
        (7.779, 1.2, 1.497),
        (2.734, 0.5, None),
        (6.852, 1.75, 1.72916),
        (-6.086, 1.35, 1.94595),
        (-11.713, d10, None),  # 10
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630146B2/example-2")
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
print(json.dumps(out))
