"""Zoom lens, 22 elements, 8.502 to 170.043 mm, f/2.23 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 25
EPD = 0.43  # no value depends on it

POSITIONS = {  # d12, d21, d24, d43
    1: (0.92, 55.826, 5.903, 0.03283002),
    2: (56.198, 5.181, 1.27, 0.03572825),
}


def rows(d12, d21, d24, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (-162.571, 1.85, 1.81183),  # 1
        (172.619, 4.28, None),
        (323.228, 7.86, 1.43496),
        (-168.07, 0.12, None),
        (189.767, 7.8, 1.43496),  # 5
        (-246.915, 6.337, None),
        (147.988, 7.27, 1.43496),
        (-389.063, 0.12, None),
        (104.439, 7.43, 1.43496),
        (-1271.953, 0.12, None),  # 10
        (68.189, 4.26, 1.82016),
        (108.928, d12, None),
        (60.872, 0.85, 1.88814),
        (12.901, 4.53, None),
        (63.272, 1.0, 1.82016),  # 15
        (49.491, 2.66, None),
        (-35.974, 2.1, 1.81643),
        (-21.281, 1.0, 1.82016),
        (74.041, 0.12, None),
        (31.367, 2.92, 1.85501),  # 20
        (1920.312, d21, None),
        (-28.332, 0.8, 1.8081),
        (36.233, 2.66, 1.85501),
        (-450.729, d24, None),
        (INF, 2.3, None),  # 25
        (-300.916, 4.7, 1.64128),
        (-27.483, 3.1, None),
        (50.925, 6.8, 1.48914),
        (-25.841, 1.3, 1.83945),
        (-113.431, 33.43, None),  # 30
        (36.472, 7.59, 1.51872),
        (-52.587, 2.49, None),
        (747.706, 4.36, 1.48914),
        (-56.558, 1.3, 1.83945),
        (23.203, 1.97, None),  # 35
        (24.642, 8.89, 1.48914),
        (-18.865, 1.3, 1.83945),
        (-36.698, 0.2, None),
        (91.697, 3.21, 1.51872),
        (-97.102, 10.39, None),  # 40
        (INF, 33.0, 1.6117),
        (INF, 13.2, 1.51825),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6490096B2/example-1")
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
print(json.dumps(out))
