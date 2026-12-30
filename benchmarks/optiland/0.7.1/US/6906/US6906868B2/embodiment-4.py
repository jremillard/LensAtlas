"""Zoom lens, 5 elements, 5.9 to 11 mm, f/3.1 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.29  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (18.23, 2.8, 0.000644),
    2: (13.14, 4.97, -0.000645),
    3: (9.23, 8.07, 0.000764),
}


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (37.235, 0.8, 1.6968),  # 1
        (9.079, d2, None),
        (INF, 1.5, None),
        (9.795, 1.62, 1.834),
        (-63.74, 1.63, None),  # 5
        (5.7, 2.45, 1.72),
        (-5.7, 0.9, 1.84666),
        (3.72, d8, None),
        (15.202, 2.07, 1.883),
        (-25.289, 3.0, None),  # 10
        (INF, 1.0, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906868B2/embodiment-4")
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
