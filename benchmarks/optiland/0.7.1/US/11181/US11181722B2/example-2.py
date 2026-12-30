"""Projection zoom lens, 19 elements, 36.59 to 48.442 mm, f/2.416 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d19, d26, d38
    1: (14.517, 61.614, 2.936, 32.803, 5.008),
    2: (20.259, 46.499, 12.309, 18.157, 19.654),
    3: (20.983, 35.705, 22.378, 3.296, 34.515),
}


def rows(d12, d14, d19, d26, d38):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (147.367, 8.665, 1.70154),  # 1
        (101.385, 14.589, None),
        (151.571, 18.579, 1.6727),
        (924.12, 7.661, None),
        (144.735, 7.17, 1.67003),  # 5
        (69.659, 22.17, None),
        (-2746.197, 5.891, 1.7552),
        (71.785, 26.757, None),
        (94.325, 18.392, 1.5168),
        (-123.924, 0.2, None),  # 10
        (INF, 3.92, 1.497),
        (85.754, d12, None),
        (-209.728, 4.549, 1.497),
        (176.257, d14, None),
        (INF, 5.345, None),  # 15
        (601.081, 8.186, 1.58913),
        (-122.181, 0.2, None),
        (88.794, 5.921, 1.7859),
        (388.048, d19, None),
        (-4292.03, 2.529, 1.437),  # 20
        (71.947, 9.016, None),
        (-102.798, 2.932, 1.437),
        (102.798, 31.475, None),
        (152.905, 7.623, 1.58144),
        (-199.306, 12.322, None),  # 25
        (INF, d26, None),
        (178.078, 8.912, 1.497),
        (-106.988, 9.648, None),
        (-88.313, 3.448, 1.883),
        (110.346, 5.983, None),  # 30
        (196.583, 7.619, 1.497),
        (-98.441, 39.669, None),
        (155.237, 11.597, 1.437),
        (-97.877, 0.203, None),
        (363.566, 3.745, 1.883),  # 35
        (82.441, 3.768, None),
        (107.26, 6.964, 1.497),
        (INF, d38, None),
        (104.818, 10.313, 1.497),
        (-436.116, 22.013, None),  # 40
        (INF, 116.5, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, 0.5, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11181722B2/example-2")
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
