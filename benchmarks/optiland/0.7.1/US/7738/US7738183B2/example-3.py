"""Zoom lens, 7 elements, 6.3 to 22.201 mm, f/2.9 to 5.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (17.31788, 6.34627, 4.45454, 0.496182),
    2: (5.25253, 16.72887, 3.17838, 0.486039),
    3: (0.95087, 26.27421, 2.73948, 0.466999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-29.8536, 4.54933e-05, -2.77291e-07, -1.03539e-09, 1.05764e-11),
    2: (-1.41184, 0.000365801, -1.83309e-07, 1.5568e-09, -2.81133e-10),
    6: (-0.420003, 3.30837e-06, -1.0899e-06, 1.75861e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (65.809, 1.55, 1.901355),  # 1
        (6.469, 2.13, None),
        (11.628, 1.8, 2.1),
        (25.073, d4, None),
        (INF, -0.5, None),  # 5
        (5.919, 2.75, 1.83),
        (26.13, 0.65, 1.733997),
        (5.024, 1.33, None),
        (24.282, 0.6, 1.922864),
        (8.24, 1.6, 1.83),  # 10
        (-21.16, d11, None),
        (15.952, 1.75, 1.83),
        (171.4, d13, None),
        (INF, 1.3, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738183B2/example-3")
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
