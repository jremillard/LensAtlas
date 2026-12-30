"""Zoom lens, 24 elements, 7.58 to 196.36 mm, f/1.8 to 2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 29
EPD = 0.38  # no value depends on it

POSITIONS = {  # d12, d20, d23, d28
    1: (0.7, 68.05, 1.81, 3.17),
    2: (37.21, 12.89, 14.62, 9.01),
    3: (58.25, 3.4, 1.1, 10.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    13: (1.99983, 1.77649e-05, -5.29341e-08, 3.29999e-10, 1.02584e-11, -2.22171e-13, 1.50679e-15, -3.44562e-18),
    25: (-0.191921, 8.11367e-07, 7.19921e-09, -1.46342e-10, 1.41032e-12, -6.88616e-15, 1.65877e-17, -1.56715e-20),
}  # fmt: skip


def rows(d12, d20, d23, d28):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (-149.059, 1.5, 1.76634),  # 1
        (133.529, 5.1, None),
        (181.054, 11.74, 1.43387),
        (-127.668, 0.2, None),
        (257.936, 7.03, 1.43387),  # 5
        (-257.936, 7.09, None),
        (165.831, 5.74, 1.43387),
        (1350.737, 0.15, None),
        (126.151, 11.11, 1.43387),
        (-221.313, 0.49, None),  # 10
        (63.698, 5.87, 1.76385),
        (108.416, d12, None),
        (107.013, 0.85, 2.0509),
        (12.679, 5.36, None),
        (-30.111, 0.6, 1.883),  # 15
        (-401.121, 6.78, 1.89286),
        (-10.83, 0.65, 2.001),
        (-126.5, 0.18, None),
        (53.124, 2.75, 1.78472),
        (-139.718, d20, None),  # 20
        (-36.661, 0.9, 1.95375),
        (125.708, 3.28, 1.92286),
        (-79.329, d23, None),
        (270.503, 6.86, 1.7725),
        (-47.332, 0.15, None),  # 25
        (43.458, 1.1, 1.89286),
        (25.98, 7.23, 1.64),
        (201.186, d28, None),
        (INF, 2.48, None),
        (-131.227, 3.4, 1.84666),  # 30
        (-38.975, 0.9, 1.816),
        (519.453, 35.0, None),
        (45.791, 4.93, 1.7552),
        (-176.937, 2.78, None),
        (367.396, 0.9, 2.001),  # 35
        (22.124, 6.97, 1.497),
        (-88.326, 0.2, None),
        (357.352, 4.77, 1.48749),
        (-28.36, 0.9, 1.883),
        (-204.507, 0.15, None),  # 40
        (43.617, 6.23, 1.48749),
        (-42.794, 4.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, 6.99, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12754404B2/example-1")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
