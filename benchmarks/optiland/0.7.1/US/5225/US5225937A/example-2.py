"""Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.11, 2.27, 0.18, 0.6693976),
    2: (1.29, 0.71, 0.56, 0.6722732),
    3: (2.1, 0.35, 0.12, 0.6480186),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (8.244, 0.1582, 1.80518),  # 1
        (3.189, 0.7232, 1.51633),
        (-7.262, 0.0226, None),
        (2.653, 0.3842, 1.6968),
        (8.741, d5, None),  # 5
        (5.67, 0.0791, 1.7725),
        (1.038, 0.3386, None),
        (-1.258, 0.0791, 1.6968),
        (1.258, 0.2938, 1.84666),
        (25.443, d10, None),  # 10
        (-2.426, 0.0904, 1.6968),
        (-17.306, d12, None),
        (5.417, 0.3277, 1.65844),
        (-2.422, 0.1695, None),
        (INF, 0.2034, None),  # 15
        (3.137, 0.3164, 1.62374),
        (-5.485, 0.1028, None),
        (-2.097, 0.1017, 1.84666),
        (-36.647, 0.0169, None),
        (2.519, 0.2938, 1.63854),  # 20
        (-7.3, 1.5284, None),
        (98.119, 0.0791, 1.834),
        (1.287, 0.0882, None),
        (3.99, 0.2147, 1.51633),
        (-2.868, 0.0169, None),  # 25
        (1.291, 0.2938, 1.57099),
        (108.96, 0.565, None),
        (INF, 0.678, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5225937A/example-2")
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
