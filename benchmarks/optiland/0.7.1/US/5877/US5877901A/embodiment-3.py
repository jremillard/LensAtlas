"""Super wide zoom lens, 11 elements, 1.6 to 3.3 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.08  # no value depends on it

POSITIONS = {  # d7, d12, d23
    1: (20.34, 1.46, 0.000478),
    2: (8.97, 5.52, 0.002351),
    3: (2.72, 10.13, 0.000718),
}


def rows(d7, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (85.212, 1.0, 1.7725),  # 1
        (8.102, 5.71, None),
        (-172.558, 1.73, 1.60311),
        (32.182, 2.91, None),
        (-15.229, 1.93, 1.804),  # 5
        (8.356, 7.06, 1.74077),
        (-21.591, d7, None),
        (-28.11, 7.6, 1.70154),
        (-9.615, 1.21, 1.84666),
        (-17.296, 0.1, None),  # 10
        (23.921, 2.51, 1.7725),
        (-92.9, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 2.0, None),
        (-15.249, 2.7, 1.84666),  # 15
        (9.847, 3.8, 1.64769),
        (-39.081, 0.1, None),
        (27.821, 4.72, 1.6968),
        (-19.16, 0.1, None),
        (11.901, 3.01, 1.7725),  # 20
        (40.546, 5.74, None),
        (INF, 3.5, 1.49782),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5877901A/embodiment-3")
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
