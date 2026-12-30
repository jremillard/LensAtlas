"""Zoom lens, 27 elements, 10.08 to 379.01 mm, f/2.05 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d16, d20, d23
    1: (0.99, 7.34, 130.33, 5.18),
    2: (123.57, 3.07, 15.4, 1.8),
}


def rows(d10, d16, d20, d23):
    """Surfaces 1 to 54: radius, thickness, index."""
    return [
        (590.424, 3.0, 1.83481),  # 1
        (150.235, 1.13, None),
        (152.134, 15.19, 1.43387),
        (-490.638, 11.26, None),
        (164.666, 9.55, 1.43387),  # 5
        (930.648, 0.2, None),
        (151.351, 12.6, 1.43387),
        (-2190.322, 0.19, None),
        (116.382, 5.44, 1.43387),
        (173.363, d10, None),  # 10
        (103.098, 1.0, 2.001),
        (23.602, 6.65, None),
        (-42.186, 0.9, 1.7725),
        (79.642, 0.52, None),
        (46.767, 3.56, 1.95906),  # 15
        (184.467, d16, None),
        (219.154, 4.47, 1.8081),
        (-45.13, 1.0, None),
        (-34.174, 1.1, 1.801),
        (-265.227, d20, None),  # 20
        (-55.168, 1.3, 1.71999),
        (71.954, 3.96, 1.84666),
        (743.24, d23, None),
        (INF, 0.5, None),
        (1059.003, 4.01, 1.60311),  # 25
        (-71.535, 0.2, None),
        (141.41, 4.82, 1.48749),
        (-307.395, 0.5, None),
        (128.099, 7.89, 1.497),
        (-51.867, 1.3, 1.84666),  # 30
        (-127.042, 0.5, None),
        (-104.723, 2.48, 1.51633),
        (-106.19, 3.0, None),
        (-149.609, 1.3, 1.816),
        (-231.108, 0.15, None),  # 35
        (42.85, 3.5, 1.84666),
        (54.702, 2.35, None),
        (74.432, 1.3, 1.7725),
        (45.454, 5.0, None),
        (-9605.266, 2.8, 1.51633),  # 40
        (-491.779, 40.0, None),
        (37.105, 8.29, 1.53775),
        (-133.573, 1.43, None),
        (188.509, 1.2, 1.883),
        (29.343, 8.74, 1.54072),  # 45
        (2377.193, 0.66, None),
        (53.259, 8.48, 1.51633),
        (-31.174, 1.2, 1.883),
        (124.957, 1.0, None),
        (95.738, 5.07, 1.71736),  # 50
        (-208.082, 5.28, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.5168),
        (INF, 8.9, None),  # 54
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10551600B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
