"""Zoom lens, 28 elements, 10.08 to 397.13 mm, f/2.05 to 3.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 29
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d16, d20, d23, d28
    1: (1.04, 5.78, 130.87, 4.7, 5.43),
    2: (124.31, 3.06, 17.52, 1.8, 1.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (-10.4816, -1.41939e-06, 1.08503e-10, -4.54085e-14),
}  # fmt: skip


def rows(d10, d16, d20, d23, d28):
    """Surfaces 1 to 55: radius, thickness, index."""
    return [
        (589.841, 3.0, 1.83481),  # 1
        (149.885, 1.3, None),
        (152.351, 15.65, 1.43387),
        (-492.047, 11.23, None),
        (160.592, 10.21, 1.43387),  # 5
        (1087.847, 0.2, None),
        (153.99, 12.42, 1.43387),
        (-2592.277, 0.23, None),
        (108.925, 5.43, 1.43387),
        (153.921, d10, None),  # 10
        (90.881, 1.0, 2.001),
        (21.685, 7.05, None),
        (-43.11, 0.9, 1.7725),
        (73.38, 0.08, None),
        (40.814, 3.56, 1.95906),  # 15
        (114.711, d16, None),
        (138.479, 4.85, 1.8081),
        (-42.915, 1.1, None),
        (-31.971, 1.1, 1.801),
        (-270.762, d20, None),  # 20
        (-52.617, 1.3, 1.71999),
        (79.855, 3.85, 1.84666),
        (2381.914, d23, None),
        (201.6, 4.2, 1.60311),
        (-119.087, 0.2, None),  # 25
        (76.463, 8.25, 1.48749),
        (-63.856, 1.3, 1.84666),
        (-92.933, d28, None),
        (INF, 1.52, None),
        (2806.069, 4.21, 1.48749),  # 30
        (-88.886, 0.5, None),
        (274.792, 5.02, 1.497),
        (-129.722, 1.3, 1.84666),
        (1030.411, 3.5, None),
        (66.646, 1.2, 1.816),  # 35
        (51.985, 0.15, None),
        (27.778, 3.92, 1.84666),
        (31.955, 5.43, None),
        (-471.209, 1.3, 1.7725),
        (46.909, 2.62, None),  # 40
        (234.294, 3.17, 1.51633),
        (-105.807, 40.0, None),
        (32.558, 6.12, 1.53775),
        (3109.36, 0.8, None),
        (59.152, 1.2, 1.883),  # 45
        (24.463, 4.7, 1.54072),
        (83.194, 0.71, None),
        (46.231, 5.42, 1.51633),
        (-35.713, 1.2, 1.883),
        (149.056, 1.5, None),  # 50
        (90.975, 3.94, 1.71736),
        (-463.366, 5.28, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.5168),
        (INF, 8.9, None),  # 55
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10551600B2/example-4")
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
print(json.dumps(out))
