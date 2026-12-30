"""Zoom lens for television cameras, 29 elements, 4.86 to 48.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 32
EPD = 0.24  # no value depends on it

POSITIONS = {  # d21, d28, d31, d52
    1: (0.952, 34.807, 13.176, 5.634897),
    2: (27.866, 6.69, 14.379, 5.625577),
    3: (40.973, 6.969, 0.993, 5.597967),
}


def rows(d21, d28, d31, d52):
    """Surfaces 1 to 52: radius, thickness, index."""
    return [
        (60.885, 2.5, 1.816),  # 1
        (32.258, 14.01, None),
        (94.376, 2.1, 1.883),
        (37.72, 16.2, None),
        (-84.058, 1.9, 1.72),  # 5
        (288.329, 0.12, None),
        (76.567, 7.2, 1.80518),
        (-1126.339, 4.31, None),
        (-158.65, 5.06, 1.56907),
        (-71.429, 8.13, None),  # 10
        (1701.623, 1.9, 1.84666),
        (59.952, 0.52, None),
        (65.359, 9.5, 1.5924),
        (-109.231, 0.12, None),
        (231.917, 9.3, 1.497),  # 15
        (-49.523, 1.9, 1.56883),
        (-147.479, 0.12, None),
        (128.969, 7.6, 1.43387),
        (-77.894, 0.12, None),
        (62.891, 3.99, 1.801),  # 20
        (150.622, d21, None),
        (34.237, 0.95, 1.7725),
        (12.324, 5.78, None),
        (-98.901, 0.95, 1.83481),
        (37.247, 2.41, None),  # 25
        (23.248, 3.39, 1.80518),
        (484.577, 1.21, 1.804),
        (57.092, d28, None),
        (-27.045, 0.9, 1.7725),
        (43.012, 2.3, 1.84666),  # 30
        (-271.96, d31, None),
        (INF, 2.65, None),
        (-89.45, 3.7, 1.48749),
        (-41.781, 0.12, None),
        (121.951, 3.4, 1.51742),  # 35
        (-238.096, 0.12, None),
        (118.268, 6.8, 1.60342),
        (-29.171, 1.25, 1.804),
        (-87.992, 34.1, None),
        (31.548, 6.35, 1.48749),  # 40
        (-76.247, 0.12, None),
        (104.105, 4.4, 1.51633),
        (-58.115, 1.3, 1.834),
        (22.168, 2.21, None),
        (31.921, 9.55, 1.48749),  # 45
        (-17.181, 1.25, 1.83481),
        (-45.223, 0.61, None),
        (88.937, 7.1, 1.48749),
        (-27.859, 5.0, None),
        (INF, 30.0, 1.60342),  # 50
        (INF, 16.2, 1.51633),
        (INF, d52, None),  # 52
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5966246A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:21]))
out["fg1a"] = focal_length(build(table[0:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
