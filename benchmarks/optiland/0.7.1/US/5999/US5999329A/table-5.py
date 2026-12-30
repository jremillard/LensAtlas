"""Zoom lens, 6 elements, 5.65 to 16.05 mm, f/4.04 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d7, d11, d13, d15
    1: (10.2765, 1.0, 2.3615, 0.5, 0.9998599),
    2: (4.3006, 1.2945, 7.0096, 1.2562, 1.276938),
    3: (1.35, 1.9619, 7.8695, 2.2356, 1.720812),
}


def rows(d2, d7, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (31.2774, 0.8, 1.8042),  # 1
        (5.2675, d2, None),
        (13.6074, 1.1, 1.8045),
        (-15.1669, 0.1, None),
        (3.4066, 1.3, 1.5168),  # 5
        (-149.6958, 0.3, None),
        (INF, d7, None),
        (-6.654, 0.8, 1.84666),
        (2.877, 1.8, None),
        (-54.0995, 1.498, 1.51823),  # 10
        (-4.046, d11, None),
        (-158.8832, 2.114, 1.62041),
        (-7.8881, d13, None),
        (INF, 3.05, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999329A/table-5")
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
