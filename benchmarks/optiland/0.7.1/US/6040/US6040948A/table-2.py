"""Zoom lens, 10 elements, 100 to 153.81 mm, f/4.63 to 7.13. Optiland 0.7.1.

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
    1: (2.66, 20.34, 19.51541),
    2: (5.31, 2.06, 72.729066),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (48.9087, 4.33, 1.7315),  # 1
        (93.3683, 4.41, None),
        (-69.0702, 2.66, 1.80501),
        (236.1169, 10.73, None),
        (-509.007, 4.07, 1.485),  # 5
        (-100.6244, 0.18, None),
        (49.6916, 1.95, 1.69285),
        (30.7467, 0.38, None),
        (34.8866, 7.35, 1.57556),
        (-80.632, d10, None),  # 10
        (INF, 5.14, None),
        (410.5979, 9.45, 1.49556),
        (-486.1689, d13, None),
        (-105.8801, 8.62, 1.6655),
        (-35.9059, 4.2, None),  # 15
        (-34.1217, 3.1, 1.80501),
        (-139.2947, 7.9, None),
        (-37.5228, 4.16, 1.80317),
        (-111.2683, 0.18, None),
        (-142.8805, 5.94, 1.805),  # 20
        (-92.3095, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040948A/table-2")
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
