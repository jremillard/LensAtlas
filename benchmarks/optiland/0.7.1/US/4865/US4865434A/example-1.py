"""Zoom lens, 14 elements, 77.9 to 194 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d25
    1: (0.9, 31.56, 80.15912),
    2: (59.16, 18.31, 80.17056),
}


def rows(d5, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (166.15, 4.51, 1.7495),  # 1
        (61.42, 7.7, 1.60311),
        (1589.87, 0.1, None),
        (105.55, 5.03, 1.48749),
        (-461.38, d5, None),  # 5
        (-536.53, 1.66, 1.804),
        (48.27, 4.81, None),
        (-49.95, 1.42, 1.7725),
        (31.81, 3.12, 1.84666),
        (660.84, d10, None),  # 10
        (INF, 1.48, None),
        (97.5, 3.56, 1.6968),
        (-126.56, 0.12, None),
        (62.56, 8.84, 1.48749),
        (-46.04, 1.98, 1.7495),  # 15
        (280.77, 0.73, None),
        (26.35, 2.91, 1.7552),
        (22.2, 4.43, 1.48749),
        (46.7, 28.18, None),
        (102.32, 3.53, 1.53358),  # 20
        (-80.99, 5.53, None),
        (-22.21, 1.1, 1.7725),
        (-79.29, 10.02, None),
        (143.09, 8.77, 1.54739),
        (-70.94, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4865434A/example-1")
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
