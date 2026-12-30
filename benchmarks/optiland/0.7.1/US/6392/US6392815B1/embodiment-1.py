"""Zoom lens, 10 elements, 2.27 to 5.91 mm, f/1.45. Optiland 0.7.1.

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
    1: (19.14, 1.0, 4.311245),
    2: (3.09, 11.88, 4.311943),
}


def rows(d6, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (31.217, 1.2, 1.755),  # 1
        (8.961, 5.02, None),
        (-68.721, 2.21, 1.84665),
        (-24.311, 0.3, None),
        (-37.946, 0.9, 1.804),  # 5
        (15.135, d6, None),
        (43.209, 2.12, 1.84665),
        (-17.642, 3.52, None),
        (-7.732, 2.85, 1.80517),
        (63.527, 0.06, None),  # 10
        (89.568, 3.57, 1.71299),
        (-9.899, 0.1, None),
        (32.611, 2.31, 1.71299),
        (-32.611, d14, None),
        (INF, 2.0, None),  # 15
        (-8.194, 3.16, 1.78472),
        (12.179, 0.41, None),
        (35.41, 2.43, 1.804),
        (-11.632, 0.22, None),
        (11.904, 3.41, 1.71299),  # 20
        (-15.771, 1.0, None),
        (INF, 3.3, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392815B1/embodiment-1")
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
