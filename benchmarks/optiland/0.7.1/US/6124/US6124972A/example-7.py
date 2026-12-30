"""Zoom lens, 14 elements, 76.6 to 291.94 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d21, d24
    1: (4.0, 35.27, 25.05, 5.62, 24.3, 44.980218),
    2: (31.5, 27.29, 33.04, 8.76, 21.17, 44.969153),
    3: (59.0, 2.12, 58.2, 25.13, 4.79, 45.082871),
}


def rows(d5, d10, d16, d18, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (105.68, 2.8, 1.80518),  # 1
        (66.24, 6.8, 1.51633),
        (-729.65, 0.2, None),
        (207.49, 4.6, 1.48749),
        (-314.15, d5, None),  # 5
        (-98.99, 1.5, 1.7725),
        (71.8, 4.5, None),
        (-33.15, 1.5, 1.51633),
        (81.89, 3.5, 1.84666),
        (-162.12, d10, None),  # 10
        (72.84, 4.3, 1.60311),
        (-67.18, 0.2, None),
        (56.13, 4.5, 1.48749),
        (-56.03, 1.5, 1.834),
        (146.88, 2.5, None),  # 15
        (INF, d16, None),
        (-36.43, 2.5, 1.51633),
        (-43.73, d18, None),
        (45.08, 2.0, 1.80518),
        (31.75, 7.0, 1.51112),  # 20
        (-111.22, d21, None),
        (-41.36, 1.5, 1.7725),
        (193.42, 3.7, 1.80518),
        (-149.01, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-7")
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
