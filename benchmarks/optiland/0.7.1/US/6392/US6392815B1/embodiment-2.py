"""Zoom lens, 10 elements, 2.28 to 5.81 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.11  # no value depends on it

POSITIONS = {  # d6, d14, d23
    1: (18.29, 1.0, 4.652956),
    2: (2.0, 11.88, 4.652893),
}


def rows(d6, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (46.385, 1.0, 1.755),  # 1
        (9.683, 4.56, None),
        (-117.053, 2.0, 1.84665),
        (-25.081, 0.1, None),
        (-46.003, 1.0, 1.804),  # 5
        (15.553, d6, None),
        (39.437, 1.97, 1.84665),
        (-17.4, 3.43, None),
        (-7.425, 2.45, 1.76182),
        (19.514, 0.75, None),  # 10
        (-57.725, 2.05, 1.62041),
        (-10.85, 0.1, None),
        (29.236, 3.1, 1.71299),
        (-11.459, d14, None),
        (INF, 2.0, None),  # 15
        (-8.41, 4.9, 1.80517),
        (17.927, 0.16, None),
        (29.364, 1.97, 1.804),
        (-11.492, 0.1, None),
        (11.398, 1.92, 1.755),  # 20
        (-43.821, 1.0, None),
        (INF, 3.76, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392815B1/embodiment-2")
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
