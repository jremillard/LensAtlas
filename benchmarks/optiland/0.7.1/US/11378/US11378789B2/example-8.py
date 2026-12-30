"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d38
    1: (1.0, 49.267, 13.75, 54.434058),
    2: (33.87, 23.339, 6.808, 54.434335),
    3: (43.739, 1.0, 19.278, 54.434957),
}


def rows(d5, d13, d22, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (158.573, 2.0, 2.001),  # 1
        (91.948, 8.573, 1.49782),
        (-1585.732, 0.1, None),
        (84.937, 7.813, 1.59319),
        (1191.702, d5, None),  # 5
        (108.791, 1.8, 1.788),
        (36.574, 8.038, None),
        (-80.559, 1.8, 1.49782),
        (130.715, 0.1, None),
        (58.23, 6.323, 1.84666),  # 10
        (-208.863, 7.694, None),
        (-75.425, 1.8, 1.95375),
        (360.429, d13, None),
        (169.455, 3.226, 1.83481),
        (-438.491, 0.4, None),  # 15
        (45.961, 4.937, 1.59319),
        (157.123, 7.817, None),
        (INF, 1.565, None),
        (-2437.915, 1.8, 1.71736),
        (45.9, 2.328, None),  # 20
        (122.231, 3.21, 1.83481),
        (-457.596, d22, None),
        (40.38, 4.365, 1.83481),
        (156.474, 0.1, None),
        (37.439, 1.8, 1.85026),  # 25
        (19.61, 6.721, 1.49782),
        (165.358, 2.209, None),
        (10194.939, 1.8, 1.83481),
        (50.974, 3.997, None),
        (-2289.058, 1.2, 1.68893),  # 30
        (21.117, 3.779, 1.84666),
        (62.561, 1.098, None),
        (181.371, 1.2, 1.58267),
        (41.402, 4.979, None),
        (96.615, 4.225, 1.49782),  # 35
        (-61.209, 8.922, None),
        (66.412, 2.594, 1.84666),
        (122.57, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11378789B2/example-8")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
