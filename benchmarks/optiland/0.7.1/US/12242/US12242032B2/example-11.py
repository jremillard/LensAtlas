"""Miniature camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7681, 0.01965, -0.0023, 0.03216, -0.0725, 0.09393, -0.0692, 0.02709, -0.0045, 0.0),
    2: (45.8003, -0.0479, 0.07745, -0.054, -0.0476, 0.13354, -0.1194, 0.05034, -0.0084, 0.0),
    3: (-2.8609, -0.1305, 0.23846, -0.2908, 0.23698, -0.1031, 0.0108, 0.00969, -0.003, 0.0),
    4: (-0.8781, -0.0856, 0.15126, -0.0468, -0.2774, 0.65417, -0.6619, 0.33681, -0.0673, 0.0),
    5: (0.0, -0.0618, -0.0157, 0.07733, -0.2544, 0.39332, -0.3533, 0.18049, -0.0399, 0.0),
    6: (0.0, -0.0948, -0.0485, 0.1701, -0.3674, 0.41646, -0.2753, 0.10654, -0.0195, 0.0),
    7: (24.7714, -0.1253, -0.0916, 0.07902, 0.06606, -0.3032, 0.34529, -0.1688, 0.03094, 0.0),
    8: (-99.0, -0.022, -0.2346, 0.17869, -0.0276, -0.0274, 0.02137, -0.0097, 0.00223, 0.0),
    9: (-49.881, -0.0321, 0.01104, -0.3632, 0.63755, -0.478, 0.17949, -0.0322, 0.002, 0.0),
    10: (1.50394, 0.14944, -0.3234, 0.26404, -0.1034, 0.01233, 0.00452, -0.0017, 0.00016, 0.0),
    11: (-99.0, 0.05255, -0.154, 0.1443, -0.0834, 0.02708, -0.0048, 0.00044, -2e-05, 0.0),
    12: (-2.9382, 0.0764, -0.0567, 0.02305, -0.0064, 0.0012, -0.0001, 8.7e-06, -2e-07, 0.0),
    13: (-5.8244, -0.0197, -0.1042, 0.09438, -0.036, 0.00755, -0.0009, 6e-05, -2e-06, 0.0),
    14: (-0.9447, -0.2204, 0.12723, -0.0644, 0.02544, -0.0072, 0.00137, -0.0002, 1.1e-05, -3e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.770763, 0.730711, 1.546),  # 1
    (14.17202, 0.100163, None),
    (5.668898, 0.18, 1.667),
    (2.64742, 0.372112, None),
    (8.43642, 0.362306, 1.546),  # 5
    (7.970624, 0.229099, None),
    (6.86515, 0.42272, 1.546),
    (36.76921, 0.245464, None),
    (-3.17407, 0.478139, 1.667),
    (-4.17541, 0.041087, None),  # 10
    (7.099919, 0.552516, 1.546),
    (-1.53067, 0.261423, None),
    (-2.51307, 0.3, 1.546),
    (1.797456, 0.23426, None),
    (INF, 0.11, 1.518),  # 15
    (INF, 0.7799997, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12242032B2/example-11")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
