"""Zoom lens, 10 elements, 3.62 to 72.39 mm, f/1.85 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19
    1: (0.55, 22.28, 5.63, 6.67),
    2: (10.66, 12.16, 3.06, 9.24),
    3: (20.78, 2.05, 9.44, 2.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.549204, -5.53825e-06, -2.35506e-07, 9.95678e-09),
    14: (-37.7037, 0.000203627, -2.32415e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (43.894, 1.2, 1.84666),  # 1
        (23.0, 4.66, 1.60311),
        (-280.034, 0.2, None),
        (20.274, 2.7, 1.6968),
        (51.12, d5, None),  # 5
        (28.122, 0.8, 1.883),
        (6.54, 2.26, None),
        (-18.942, 0.6, 1.804),
        (7.022, 0.86, None),
        (8.972, 1.52, 1.92286),  # 10
        (36.078, d11, None),
        (INF, 1.56, None),
        (6.952, 3.01, 1.58313),
        (-42.383, 0.15, None),
        (10.978, 0.7, 1.8466),  # 15
        (6.327, d16, None),
        (12.88, 2.95, 1.48749),
        (-5.663, 0.6, 1.8061),
        (-9.592, d19, None),
        (INF, 2.0, 1.51633),  # 20
        (INF, 1.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390936B2/example-2")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
