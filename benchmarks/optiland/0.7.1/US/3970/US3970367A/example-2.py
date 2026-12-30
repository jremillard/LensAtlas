"""Zoom lens, 15 elements, 85 to 300.068 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d17, d26
    1: (2.8572, 81.89398, 10.0, 104.787046),
    2: (55.06863, 16.08068, 23.60195, 104.780613),
    3: (82.8572, 1.89398, 10.0, 104.787047),
}


def rows(d5, d10, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (768.43, 3.0, 1.72151),  # 1
        (135.54, 8.5, 1.58913),
        (-268.23, 0.1, None),
        (112.94, 4.91, 1.58913),
        (312.60436, d5, None),  # 5
        (INF, 1.5, 1.713),
        (69.033, 5.5, None),
        (-83.735, 1.5, 1.713),
        (69.39, 3.85, 1.80518),
        (-838.68202, d10, None),  # 10
        (148.07, 4.76, 1.58913),
        (-102.58, 0.1, None),
        (125.38, 3.6, 1.58913),
        (-298.46, 0.1, None),
        (130.08, 6.03, 1.58913),  # 15
        (-81.151, 3.0, 1.80518),
        (458.21296, d17, None),
        (-73.716, 3.9, 1.60342),
        (-27.189, 1.4, 1.64),
        (-2064.3, 4.96, None),  # 20
        (22.985, 4.88, 1.58913),
        (36.947, 1.81, None),
        (117.48, 1.6, 1.66892),
        (25.006, 5.84, None),
        (-152.69, 3.5, 1.51112),  # 25
        (-35.19362, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3970367A/example-2")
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
