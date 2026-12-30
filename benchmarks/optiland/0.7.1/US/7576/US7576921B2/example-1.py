"""Zoom projection lens, 13 elements, 21.79 to 31.85 mm, f/1.85 to 2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d12, d15, d23, d29
    1: (2.0, 17.25, 27.18, 22.66, 1.74, 0.5, 5.065797),
    2: (2.0, 5.79, 26.08, 16.18, 11.65, 9.63, 5.111195),
    3: (2.0, 0.32, 16.49, 17.47, 14.9, 20.16, 5.178128),
    4: (2.2, 16.67, 27.18, 22.66, 1.74, 0.5, 5.06857),
    5: (1.8, 17.83, 27.18, 22.66, 1.74, 0.5, 5.055566),
    6: (2.2, -0.25, 16.49, 17.47, 14.9, 20.16, 5.174365),
    7: (1.8, 0.9, 16.49, 17.47, 14.9, 20.16, 5.156193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.967e-05, -9.811e-08, 3.034e-10, -4.865e-13, 2.697e-16),
    4: (-1.279, 2.582e-05, -1.149e-07, 3.036e-10, -4.48e-13, -2.078e-16),
    13: (0.0, -3.879e-06, 5.625e-09, -4.265e-11, 6.893e-13, -1.596e-15),
    14: (0.0, -2.145e-06, 5.69e-09, -3.216e-11, 7.085e-13, -1.806e-15),
}  # fmt: skip


def rows(d6, d8, d10, d12, d15, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (39.281, 2.32, 1.805),  # 1
        (20.39, 6.31, None),
        (173.744, 3.6, 1.529),
        (30.994, 10.35, None),
        (-22.72, 1.9, 1.487),  # 5
        (590.397, d6, None),
        (431.325, 6.38, 1.612),
        (-35.434, d8, None),
        (152.532, 3.37, 1.834),
        (-170.845, d10, None),  # 10
        (40.304, 4.69, 1.516),
        (804.656, d12, None),
        (-137.453, 2.17, 1.583),
        (-67.225, 0.5, None),
        (INF, d15, None),  # 15
        (-82.657, 1.1, 1.834),
        (22.6, 7.44, 1.496),
        (-24.365, 1.67, None),
        (-20.49, 1.4, 1.834),
        (47.51, 6.98, 1.622),  # 20
        (-39.76, 0.5, None),
        (114.757, 9.53, 1.487),
        (-28.901, d23, None),
        (79.636, 3.46, 1.805),
        (12542.577, 1.5, None),  # 25
        (INF, 32.76, 1.516),
        (INF, 5.0, None),
        (INF, 21.0, 1.672),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576921B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
