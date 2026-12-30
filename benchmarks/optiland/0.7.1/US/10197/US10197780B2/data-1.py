"""Zoom lens, 18 elements, 8.76 to 127.38 mm, f/2.88 to 4.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.44  # no value depends on it

POSITIONS = {  # d7, d15, d16, d25, d28
    1: (0.72, 35.84, 14.36, 3.14, 16.45),
    2: (24.55, 12.01, 0.7, 16.56, 16.69),
    3: (34.76, 1.8, 0.7, 16.26, 16.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (26781.9, 8.01158e-05, -2.29086e-06, 1.1297e-08),
    11: (16.3872, 2.03794e-05, -2.52446e-06, 1.14776e-08),
    17: (-0.236021, -1.27121e-05, -1.17494e-08, -8.03485e-11),
    18: (-46.2882, 6.13863e-06, -1.72511e-09, -1.94674e-11),
}  # fmt: skip


def rows(d7, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (214.09, 1.47, 1.9165),  # 1
        (40.748, 6.31, 1.43875),
        (-189.371, 0.17, None),
        (92.942, 1.78, 1.76385),
        (196.508, 0.17, None),  # 5
        (41.556, 4.6, 1.76385),
        (5650.182, d7, None),
        (-3933.506, 0.82, 1.83481),
        (11.758, 4.18, None),
        (1462.054, 0.62, 1.58313),  # 10
        (44.234, 3.4, None),
        (-13.983, 0.62, 1.437),
        (-156.68, 0.17, None),
        (108.152, 1.81, 1.92286),
        (-57.051, d15, None),  # 15
        (INF, d16, None),
        (16.081, 4.41, 1.58313),
        (-89.455, 3.06, None),
        (90.014, 0.63, 1.834),
        (17.078, 1.2, None),  # 20
        (34.311, 2.64, 1.437),
        (-48.019, 0.5, None),
        (20.461, 0.68, 1.95375),
        (13.96, 4.01, 1.53775),
        (-72.479, d25, None),  # 25
        (-56.965, 1.22, 2.00069),
        (-22.518, 0.83, 1.6968),
        (20.737, d28, None),
        (215.424, 4.31, 1.497),
        (-17.616, 0.75, 2.00069),  # 30
        (-33.477, 0.17, None),
        (28.721, 4.39, 1.53775),
        (-48.02, 5.31, None),
        (INF, 2.0, 1.51633),
        (INF, 7.16, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10197780B2/data-1")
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
print(json.dumps(out))
