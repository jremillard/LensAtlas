"""Zoom lens, 5 elements, 5.9 to 11 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d10, d12
    1: (17.29, 3.0, -0.004144),
    2: (11.07, 4.4, -0.006088),
    3: (6.3, 6.4, -0.007314),
}


def rows(d2, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (27.104, 0.8, 1.72916),  # 1
        (7.508, d2, None),
        (INF, 1.5, None),
        (6.86, 3.33, 1.883),
        (-249.107, 1.0, None),  # 5
        (5.236, 2.1, 1.48749),
        (-4.256, 0.9, 1.84666),
        (4.256, 2.2, None),
        (16.569, 1.73, 1.84666),
        (-16.569, d10, None),  # 10
        (INF, 1.0, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906868B2/embodiment-2")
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
