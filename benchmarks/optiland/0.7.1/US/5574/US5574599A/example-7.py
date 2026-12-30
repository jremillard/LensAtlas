"""Zoom lens, 8 elements, 36.04 to 101.81 mm, f/3.95 to 8.26. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (23.2, 13.23, 15.12579),
    2: (12.2, 9.92, 28.561243),
    3: (1.2, 6.92, 59.011531),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-118.409, 1.3, 1.8061),  # 1
        (22.211, 2.19, None),
        (24.158, 4.0, 1.74077),
        (87.982, d4, None),
        (34.227, 3.0, 1.51633),  # 5
        (-59.768, 1.7, None),
        (17.949, 4.0, 1.51742),
        (-501.981, 1.41, None),
        (-43.4, 5.0, 1.84666),
        (28.338, 0.62, None),  # 10
        (173.359, 3.0, 1.69895),
        (-32.551, d12, None),
        (771.944, 3.5, 1.68893),
        (-35.79, 4.39, None),
        (-15.346, 1.4, 1.713),  # 15
        (-138.628, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-7")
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
