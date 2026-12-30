"""Zoom lens, 19 elements, 7.5 to 75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.38  # no value depends on it

POSITIONS = {  # d7, d13, d16, d22, d26, d33
    1: (1.067, 27.82, 9.631, 3.5, 5.0, 21.205397),
    2: (15.64, 12.643, 10.237, 1.78, 6.72, 21.205083),
    3: (22.651, 6.157, 9.71, 2.76, 5.74, 21.205343),
    4: (28.99, 2.707, 6.823, 4.28, 4.22, 21.202505),
    5: (31.48, 3.506, 3.532, 1.88, 6.62, 21.203126),
}


def rows(d7, d13, d16, d22, d26, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (-263.158, 1.3, 1.7618),  # 1
        (63.091, 7.02, 1.5725),
        (-133.333, 0.2, None),
        (76.336, 4.62, 1.6935),
        (-256.41, 0.2, None),  # 5
        (36.496, 3.15, 1.6935),
        (58.824, d7, None),
        (28.986, 1.0, 1.6935),
        (14.245, 6.0, None),
        (-29.586, 0.8, 1.6935),  # 10
        (29.586, 2.8, 1.7847),
        (-51.282, 0.8, 1.6935),
        (44.944, d13, None),
        (-14.903, 0.8, 1.6935),
        (12.107, 1.64, 1.7847),  # 15
        (81.633, d16, None),
        (337.268, 2.4, 1.5163),
        (-23.627, 0.2, None),
        (39.093, 2.4, 1.5163),
        (-49.963, 1.0, None),  # 20
        (-21.115, 1.0, 1.74),
        (-30.626, d22, None),
        (16.793, 3.0, 1.5163),
        (-74.349, 1.2, None),
        (-41.667, 1.0, 1.7495),  # 25
        (31.223, d26, None),
        (25.214, 1.0, 1.7408),
        (16.851, 1.25, None),
        (27.647, 3.0, 1.5163),
        (-21.801, 0.2, None),  # 30
        (20.282, 2.4, 1.5163),
        (-25.006, 1.0, 1.744),
        (182.273, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3961845A/table-i")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
