"""Zoom lens, 21 elements, 72.0978 to 193.9693 mm, f/4.0949 to 4.1501. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d18, d26, d29, d38
    1: (1.6826, 25.3374, 22.0, 7.0065, 8.9636, 40.63306),
    2: (25.5853, 20.888, 2.5467, 4.2392, 11.7309, 40.555328),
    3: (45.02, 1.5, 2.5, 2.0, 13.9701, 40.598664),
}


def rows(d6, d13, d18, d26, d29, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (94.127, 2.0, 2.001),  # 1
        (71.8111, 0.15, None),
        (69.364, 7.77, 1.437),
        (-1134.6163, 0.15, None),
        (57.0637, 7.35, 1.437),  # 5
        (257.4097, d6, None),
        (-243.0669, 1.3, 1.91082),
        (39.1217, 6.65, None),
        (-151.5056, 1.25, 1.497),
        (43.9589, 3.68, 1.92286),  # 10
        (-15626.9104, 2.0, None),
        (-68.963, 1.5, 1.883),
        (-370.6611, d13, None),
        (-472.0614, 2.36, 1.83481),
        (-86.732, 0.15, None),  # 15
        (103.6921, 3.27, 1.63854),
        (-95.9046, 1.4, 1.92286),
        (-476.7769, d18, None),
        (40.4601, 2.73, 1.7495),
        (863.4534, 0.15, None),  # 20
        (27.6913, 4.6, 1.497),
        (INF, 1.25, 1.90366),
        (25.974, 6.0, None),
        (INF, 0.5, None),
        (53.6653, 2.8, 1.497),  # 25
        (-346.6466, d26, None),
        (284.4262, 2.4, 1.84666),
        (-49.7983, 0.8, 1.744),
        (30.4894, d29, None),
        (37.4644, 4.57, 1.55332),  # 30
        (-78.275, 0.9, 1.92286),
        (-177.7535, 3.5, None),
        (38.1813, 1.0, 1.5168),
        (31.1392, 3.35505, None),
        (-313.6007, 3.44667, 1.60342),  # 35
        (-34.371, 3.75014, None),
        (-34.027, 1.0, 1.713),
        (247.5257, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9423598B2/example-3")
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
