"""Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d15
    1: (15.98, 2.22, 2.78),
    2: (5.04, 7.76, 2.92),
    3: (0.15, 19.97, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000229991, -1.73683e-06, -5.74375e-09),
    2: (-0.636, -1.03611e-06, 6.07445e-06, -1.89803e-07),
    6: (0.0, -0.000556571, 5.87494e-06, -2.89756e-06),
    7: (0.0, 0.000284429, 2.16646e-06, -1.8919e-06),
    15: (0.0, 0.00015, -3e-06, 0.0),
    16: (0.0, -0.000334054, -4.65676e-05, 0.0),
    17: (0.0, 0.000535476, -6.21987e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-26.034, 0.85, 1.85135),  # 1
        (6.583, 1.3, None),
        (11.529, 1.8, 2.0018),
        (43.415, d4, None),
        (INF, 0.0, None),  # 5
        (4.798, 1.8, 1.85135),
        (-73.591, 0.1, None),
        (42.296, 1.4, 2.00069),
        (3.797, 0.4, None),
        (5.771, 1.3, 1.497),  # 10
        (-17.361, 0.5, None),
        (INF, d12, None),
        (-179.881, 0.6, 1.883),
        (11.0, 2.3, 1.73077),
        (-10.908, d15, None),  # 15
        (-9.8, 0.85, 1.5254),
        (-30.533, 0.1, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8159755B2/example-2")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
