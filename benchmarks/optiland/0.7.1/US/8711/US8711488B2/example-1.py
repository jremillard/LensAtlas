"""Zoom lens, 7 elements, 3.899 to 10.924 mm, f/2.89 to 5.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (0.95, 7.6, 2.0),
    2: (2.603, 2.687, 5.26),
    3: (0.96, 1.229, 8.361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (7.326989, -0.0001485115, 1.764811e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.139682, 6.962799e-05, 3.917991e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-37.36785, -0.001871094, -0.0001483507, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (63.4419, -0.003331952, -4.11824e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.7662455, 0.002361634, 0.0002225963, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.866194, 0.0003997106, 0.0001382619, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.711727, -0.0004938584, -0.0002533721, -0.0001007973, -4.268523e-05, 0.0, 0.0, 0.0),
    13: (0.9378494, 0.004240434, 0.001138424, -7.430571e-05, -0.0001687414, -0.0001010466, -2.258784e-05, 3.513228e-05),
    15: (-4.067028, -0.00305735, 5.2586e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.237, 0.7, 1.5247),  # 1
        (5.737, 1.5, None),
        (INF, 1.2, 1.84666),
        (-75.0, d4, None),
        (17.685, 1.0, 1.6209),  # 5
        (-33.575, 0.33, None),
        (-5.948, 0.5, 1.62),
        (25.102, d8, None),
        (INF, 0.104, None),
        (2.426, 1.6, 1.497),  # 10
        (-8.84, 0.1, None),
        (7.012, 0.52, 1.585),
        (2.678, d13, None),
        (-9.7, 0.9, 1.5247),
        (-5.501, 0.32, None),  # 15
        (INF, 0.3, 1.51633),
        (INF, 3.697, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8711488B2/example-1")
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
