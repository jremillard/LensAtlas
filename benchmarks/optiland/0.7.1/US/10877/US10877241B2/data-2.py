"""Zoom lens, 17 elements, 72.1 to 194.99 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26, d28, d32
    1: (4.31, 19.53, 8.25, 5.19, 11.57, 22.75, 13.163584),
    2: (38.33, 8.61, 9.68, 3.76, 8.99, 19.36, 19.134271),
    3: (65.15, 2.19, 12.28, 1.16, 0.99, 23.75, 22.762089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.53384e-06, -6.47368e-11, 1.02903e-12, 1.95023e-14),
    14: (0.0, 2.54451e-08, -2.08371e-09, 6.969e-12, 6.62087e-15),
    31: (-1.53025, -3.08663e-06, 1.48626e-08, -5.30224e-11, 5.71026e-14),
    32: (0.0, -4.22388e-06, 9.26149e-09, -3.61802e-11, 3.18024e-14),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (92.123, 7.6, 1.53775),  # 1
        (395.909, 0.2, None),
        (104.477, 2.8, 1.6134),
        (50.193, 0.1, None),
        (50.367, 13.35, 1.43387),  # 5
        (2020.071, d6, None),
        (-541.6, 1.6, 1.76385),
        (63.772, 3.76, None),
        (-70.848, 1.4, 1.59522),
        (66.96, 3.06, 1.85478),  # 10
        (532.626, d11, None),
        (INF, 0.5, None),
        (45.242, 7.06, 1.497),
        (-75.602, d14, None),
        (-32.197, 1.5, 1.54072),  # 15
        (53.953, 3.21, 1.84666),
        (569.16, d17, None),
        (162.344, 3.95, 1.59349),
        (-60.414, 0.15, None),
        (304.624, 1.6, 2.0509),  # 20
        (32.443, 7.52, 1.497),
        (-79.721, 0.15, None),
        (43.634, 4.5, 1.59551),
        (393.6, 0.15, None),
        (62.576, 4.15, 1.59349),  # 25
        (-376.353, d26, None),
        (160.904, 1.1, 1.59522),
        (24.26, d28, None),
        (-255.241, 3.39, 1.85478),
        (-61.402, 3.68, None),  # 30
        (-24.292, 2.0, 1.497),
        (-86.058, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877241B2/data-2")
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
