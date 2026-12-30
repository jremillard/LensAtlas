"""Zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.9 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d3, d12
    1: (19.25, 1.8),
    2: (5.97, 5.82),
    3: (2.08, 9.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000293453, -2.64599e-06, -2.24119e-08, 2.97856e-10),
    3: (0.0, 0.000113735, 4.24332e-06, -2.79169e-07, 2.92069e-09),
    5: (0.0, 9.14199e-05, -0.000131362, 3.90582e-05, -4.1467e-06),
    7: (0.0, 0.00288368, -0.000444459, 0.000192375, -2.13182e-05),
    10: (0.0, 0.00106607, 3.48197e-05, 6.44665e-06, 0.0),
}  # fmt: skip


def rows(d3, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-17.815, 0.5, 1.497),  # 1
        (10.941, 1.15, 1.84666),
        (13.902, d3, None),
        (INF, -0.04, None),
        (4.551, 1.83, 1.72916),  # 5
        (8.057, 1.2, 1.497),
        (5.646, 0.5, None),
        (7.883, 1.75, 1.72916),
        (1190.884, 1.35, 1.94595),
        (8.753, 4.29, None),  # 10
        (8.0, 2.63, 1.7552),
        (13.916, d12, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.39, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630146B2/example-3")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
