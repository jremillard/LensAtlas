"""Zoom lens, 13 elements, 4.63 to 55.71 mm, f/2.06 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d21, d23
    1: (0.6, 24.4, 1.0, 6.36, 5.76, 1.999581),
    2: (11.79, 12.72, 1.87, 3.42, 8.33, 1.997561),
    3: (19.36, 3.0, 6.0, 4.37, 5.4, 1.997525),
    4: (0.6, 24.4, 1.1, 6.37, 5.65, 2.01027),
    5: (11.79, 12.72, 2.0, 3.23, 8.38, 2.00541),
    6: (19.36, 3.0, 7.5, 1.7, 6.56, 1.99907),
}


def rows(d5, d10, d14, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (57.077, 0.8, 1.80518),  # 1
        (24.623, 6.5, 1.58913),
        (-314.334, 0.2, None),
        (21.851, 4.1, 1.6968),
        (64.257, d5, None),  # 5
        (94.656, 0.65, 1.7725),
        (7.065, 3.7, None),
        (-23.446, 0.6, 1.7725),
        (9.27, 2.2, 1.84666),
        (49.139, d10, None),  # 10
        (45.554, 1.85, 1.62299),
        (-23.79, 0.2, None),
        (12.449, 2.5, 1.48749),
        (-39.209, d14, None),
        (-18.72, 0.65, 1.6968),  # 15
        (20.41, d16, None),
        (29.244, 2.3, 1.6968),
        (-26.376, 0.2, None),
        (13.796, 0.6, 1.84666),
        (6.355, 3.3, 1.58913),  # 20
        (111.739, d21, None),
        (INF, 4.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5388004A/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
