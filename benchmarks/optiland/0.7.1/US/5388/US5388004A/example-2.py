"""Zoom lens, 13 elements, 4.63 to 54.69 mm, f/1.85 to 2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d21, d23
    1: (0.6, 24.4, 1.0, 6.28, 5.62, 2.00355),
    2: (11.81, 12.73, 1.45, 3.4, 8.5, 2.00994),
    3: (19.36, 3.0, 3.64, 5.86, 6.05, 1.999262),
    4: (0.6, 24.4, 1.0, 6.25, 5.65, 1.99458),
    5: (11.81, 12.58, 1.6, 3.3, 8.6, 2.01198),
    6: (19.36, 2.64, 4.0, 3.16, 8.74, 2.01506),
}


def rows(d5, d10, d14, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (62.262, 0.8, 1.80518),  # 1
        (25.584, 6.8, 1.58913),
        (-161.533, 0.2, None),
        (21.787, 4.1, 1.6968),
        (62.315, d5, None),  # 5
        (111.811, 0.65, 1.7725),
        (6.837, 3.7, None),
        (-18.265, 0.6, 1.7725),
        (9.544, 2.2, 1.84666),
        (158.255, d10, None),  # 10
        (50.836, 1.85, 1.62299),
        (-26.19, 0.2, None),
        (11.557, 2.8, 1.48749),
        (-29.187, d14, None),
        (-17.629, 0.65, 1.6968),  # 15
        (17.521, d16, None),
        (30.74, 2.3, 1.6968),
        (-26.225, 0.2, None),
        (13.237, 0.6, 1.84666),
        (6.467, 3.9, 1.58913),  # 20
        (99.517, d21, None),
        (INF, 4.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5388004A/example-2")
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
