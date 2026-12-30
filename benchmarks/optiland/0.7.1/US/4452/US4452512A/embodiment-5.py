"""Zoom lens, 7 elements, 36 to 68 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (36.911, 47.110012),
    2: (0.767, 68.686923),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (45.2632, 2.24, 1.6228),  # 1
        (23.6043, 8.01, None),
        (373.8232, 2.14, 1.6228),
        (35.669, 4.763, None),
        (32.1537, 4.23, 1.64769),  # 5
        (72.9747, d6, None),
        (42.6462, 3.441, 1.6583),
        (-155.773, 0.152, None),
        (25.6664, 3.65, 1.6583),
        (161.4985, 4.267, None),  # 10
        (-75.8712, 4.204, 1.80518),
        (21.7747, 5.598, None),
        (340.309, 3.877, 1.62606),
        (-28.7092, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4452512A/embodiment-5")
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
