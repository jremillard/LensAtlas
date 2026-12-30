"""Zoom lens, 15 elements, 36.2 to 102 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17, d28
    1: (1.444, 16.612, 10.4, 56.562807),
    2: (17.051, 3.009, 8.4, 56.557624),
    3: (23.459, 2.924, 2.073, 56.565574),
}


def rows(d7, d15, d17, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (118.603, 2.8, 1.80518),  # 1
        (46.402, 6.97, 1.65844),
        (127.02, 0.1, None),
        (71.531, 4.24, 1.6968),
        (189.422, 0.1, None),  # 5
        (46.371, 6.26, 1.6968),
        (173.027, d7, None),
        (220.423, 1.6, 1.83481),
        (23.904, 1.81, None),
        (41.883, 1.5, 1.804),  # 10
        (19.011, 4.6, None),
        (-189.831, 1.3, 1.6968),
        (45.629, 0.39, None),
        (28.39, 4.04, 1.84666),
        (-6974.39, d15, None),  # 15
        (-34.387, 1.4, 1.6968),
        (-91.235, d17, None),
        (63.15, 2.92, 1.6968),
        (-63.352, 0.1, None),
        (28.661, 4.69, 1.54072),  # 20
        (-35.874, 1.2, 1.804),
        (INF, 6.68, None),
        (-159.879, 1.5, 1.84666),
        (32.418, 2.3, None),
        (-96.759, 3.07, 1.60311),  # 25
        (-27.265, 0.16, None),
        (42.353, 3.3, 1.60311),
        (4211.79, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4390248A/example-1")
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
