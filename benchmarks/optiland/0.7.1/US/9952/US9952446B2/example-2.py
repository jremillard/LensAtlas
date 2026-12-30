"""Zoom lens, 12 elements, 17.89 to 85.85 mm, f/1.85 to 2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.89  # no value depends on it

POSITIONS = {  # d7, d13, d19, d21
    1: (2.11, 20.49, 4.13, 4.62),
    2: (14.67, 7.94, 5.18, 3.57),
    3: (21.14, 1.47, 1.68, 7.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.62351, -3.47317e-05, 2.53574e-07, 1.50103e-09),
    16: (0.0, 9.05548e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d13, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (46.569, 5.2, 1.48749),  # 1
        (-1625.085, 0.15, None),
        (30.944, 4.8, 1.497),
        (93.502, 9.97, None),
        (18.656, 5.0, 1.48749),  # 5
        (289.077, 1.0, 1.8061),
        (16.267, d7, None),
        (23.763, 0.6, 1.83481),
        (8.833, 1.79, None),
        (-12.208, 0.5, 1.6968),  # 10
        (28.817, 1.58, None),
        (28.802, 1.3, 1.85478),
        (-54.459, d13, None),
        (INF, 1.5, None),
        (12.471, 3.6, 1.6935),  # 15
        (-27.368, 2.45, None),
        (74.065, 0.6, 1.85478),
        (9.026, 3.6, 1.48749),
        (-18.383, d19, None),
        (-64.502, 0.55, 1.63854),  # 20
        (10.376, d21, None),
        (21.255, 1.8, 2.001),
        (-35.167, 2.0, None),
        (INF, 2.34, 1.51633),
        (INF, 3.31, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9952446B2/example-2")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
