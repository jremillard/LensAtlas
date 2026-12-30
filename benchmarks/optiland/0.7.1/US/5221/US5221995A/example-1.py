"""Zoom lens, 12 elements, 8.24 to 46.56 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (0.8, 21.88, 2.38, 7.699011),
    2: (18.18, 2.88, 4.0, 7.698412),
    3: (22.42, 1.76, 0.88, 7.69446),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (64.302, 1.5, 1.80518),  # 1
        (32.794, 8.06, 1.60311),
        (-2218.267, 0.1, None),
        (29.816, 5.17, 1.6968),
        (89.31, d5, None),  # 5
        (53.839, 1.0, 1.7725),
        (8.18, 4.25, None),
        (-22.22, 1.0, 1.7725),
        (33.489, 0.1, None),
        (18.842, 2.69, 1.84666),  # 10
        (-132.129, d11, None),
        (-27.391, 1.0, 1.76182),
        (8843.326, d13, None),
        (55.233, 5.5, 1.7725),
        (-21.688, 0.1, None),  # 15
        (15.967, 3.47, 1.6516),
        (278.837, 1.18, None),
        (-28.952, 3.7, 1.80518),
        (-294.547, 0.77, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.4, None),
        (INF, 6.42, None),
        (19.433, 1.0, 1.80518),
        (9.628, 0.39, None),
        (12.472, 2.73, 1.6968),  # 25
        (-38.351, 0.5, None),
        (INF, 4.7, 1.49782),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5221995A/example-1")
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
