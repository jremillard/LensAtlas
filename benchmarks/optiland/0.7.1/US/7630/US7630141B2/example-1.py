"""Zoom lens, 13 elements, 6.1 to 89.99 mm, f/2.9 to 4.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d24, d26
    1: (0.7, 19.78, 1.5, 8.76, 5.58, 1.904159),
    2: (23.5, 3.83, 3.55, 8.45, 11.94, 1.902644),
    3: (38.58, 1.53, 3.65, 20.13, 3.44, 1.894502),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-1415.07, -5.53469e-05, 7.53066e-06, -1.4927e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (70.9695, 1.3, 1.8061),  # 1
        (32.9073, 4.5, 1.496999),
        (-111.7649, 0.1, None),
        (26.742, 2.4, 1.603112),
        (52.6149, d5, None),  # 5
        (28.2339, 0.7, 1.882997),
        (6.139, 2.6, None),
        (-22.7407, 0.6, 1.696797),
        (23.8455, 0.4, None),
        (12.0313, 1.7, 1.92286),  # 10
        (37.6285, d11, None),
        (INF, 1.5, None),
        (13.813, 2.0, 1.6935),
        (-95.8833, 3.0, None),
        (51.595, 0.6, 1.84666),  # 15
        (10.7382, 0.272, None),
        (11.7596, 1.7, 1.603112),
        (-18.7628, d18, None),
        (29.5071, 1.2, 1.761821),
        (51.5358, 0.6, 1.603112),  # 20
        (10.0344, d21, None),
        (18.6244, 3.2, 1.804),
        (-12.1545, 0.6, 1.805181),
        (-54.279, d24, None),
        (INF, 1.2, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630141B2/example-1")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
