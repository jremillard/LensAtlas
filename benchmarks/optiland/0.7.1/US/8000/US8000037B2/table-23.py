"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2649, -0.03276, -0.4623, 1.943, -3.188, -8.833, 32.1, -30.28, 5.518, 2.944),
    4: (11.68, 0.01526, -0.3562, 2.877, -9.897, -4.463, 54.92, 13.66, -30.19, -327.1),
    5: (-83.73, -0.5455, 0.482, -5.916, 8.235, 14.92, -59.82, -29.28, -78.29, -239.5),
    8: (-10000000.0, 0.07988, -0.1004, 0.04348, 0.0006842, -0.008038, -0.0008393, 0.001066, 0.0002797, -0.0001176),
    9: (-1.225, 0.1379, -0.02145, -0.004077, 0.0007149, 0.0005859, -0.0001071, 0.0, 0.0, 0.0),
    12: (-10000000.0, 0.2209, -0.3185, 0.1522, -0.01965, -0.005821, 0.0008209, 0.0003986, 2.247e-05, -2.661e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.91943828, 0.35, 1.5071),  # 1
    (INF, 0.3, 1.544199),
    (INF, 0.08, 1.5834),
    (5.098205521, 0.433880209, None),
    (-4.421225003, 0.228277473, 1.5834),  # 5
    (INF, 0.837025075, 1.544199),
    (INF, 0.235512629, 1.5834),
    (-4841.630659, 0.175353855, None),
    (-2.249430254, 0.05, 1.5737),
    (INF, 0.3, 1.544199),  # 10
    (INF, 0.13, 1.5737),
    (8.115939852, 0.059298284, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000037B2/table-23")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
