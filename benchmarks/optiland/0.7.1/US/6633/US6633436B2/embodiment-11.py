"""Zoom lens for a projector, 12 elements, 36.52 to 43.81 mm, f/2 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (8.59, 2.03, 2.85, 12.17, 0.59, 0.7485),
    2: (4.08, 1.51, 3.8, 12.41, 4.42, 0.7557),
    3: (0.67, 0.99, 4.74, 12.25, 7.56, 0.7585),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (309.395, 3.35, 1.65844),  # 1
        (-188.927, 0.19, None),
        (51.996, 2.2, 1.60311),
        (24.057, 8.8, None),
        (-46.4, 1.7, 1.51633),  # 5
        (206.471, 3.03, None),
        (82.675, 1.8, 1.834),
        (170.474, d8, None),
        (71.248, 3.51, 1.79952),
        (-71.248, 0.91, None),  # 10
        (-38.872, 1.3, 1.69895),
        (-138.142, d12, None),
        (37.928, 4.18, 1.6968),
        (-92.148, 3.95, None),
        (INF, d15, None),  # 15
        (76.399, 1.1, 1.51633),
        (20.701, d17, None),
        (-15.886, 1.55, 1.76182),
        (169.542, 8.27, 1.51633),
        (-21.741, 0.19, None),  # 20
        (-241.004, 5.43, 1.6968),
        (-39.919, d22, None),
        (77.964, 6.17, 1.7859),
        (-117.685, 15.0, None),
        (INF, 32.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633436B2/embodiment-11")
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
