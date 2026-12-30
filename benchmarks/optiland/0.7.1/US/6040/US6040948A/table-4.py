"""Zoom lens, 10 elements, 100 to 153.76 mm, f/4.63 to 7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (3.53, 18.04, 19.229113),
    2: (5.3, 1.79, 70.339023),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (50.7484, 5.73, 1.71725),  # 1
        (173.96, 3.44, None),
        (-99.7978, 2.65, 1.80501),
        (104.696, 12.75, None),
        (-280.9465, 4.07, 1.485),  # 5
        (-143.2412, 0.55, None),
        (51.8286, 1.94, 1.61868),
        (31.2293, 0.36, None),
        (36.1151, 6.42, 1.58776),
        (-94.9104, d10, None),  # 10
        (INF, 5.13, None),
        (946.9778, 9.69, 1.62208),
        (-188.4805, d13, None),
        (-97.5346, 8.47, 1.61775),
        (-34.2705, 4.29, None),  # 15
        (-33.998, 3.09, 1.80502),
        (-123.0461, 8.02, None),
        (-35.0322, 4.15, 1.805),
        (-105.804, 0.18, None),
        (-147.2813, 6.09, 1.805),  # 20
        (-91.7896, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040948A/table-4")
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
