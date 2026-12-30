"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (7.73, 10.89035),
    2: (5.21, 21.41335),
    3: (3.5, 34.902),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.809, 2.0, 1.5927),  # 1
        (23.76, 1.77, None),
        (-15.597, 0.8, 1.7725),
        (-61.422, 4.09, None),
        (30.344, 1.95, 1.84666),  # 5
        (9.708, 3.18, 1.5927),
        (-38.45, 0.2, None),
        (20.17, 2.84, 1.497),
        (-20.004, d9, None),
        (60.81, 3.57, 1.7552),  # 10
        (-13.719, 0.2, None),
        (-15.611, 1.2, 1.883),
        (54.078, 3.78, None),
        (-9.361, 1.3, 1.883),
        (-29.383, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/example-10")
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
