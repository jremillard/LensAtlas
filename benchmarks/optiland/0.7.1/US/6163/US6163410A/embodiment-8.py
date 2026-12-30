"""Zoom lens, 7 elements, 6.55 to 19.46 mm, f/3.6 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (11.53674, 2.09559, 2.60453),
    2: (5.9688, 2.70333, 7.5784),
    3: (0.5, 7.71887, 8.04678),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (40.908, 0.7999, 1.6968),  # 1
        (5.7662, 1.4033, None),
        (6.1102, 1.2293, 1.84666),
        (7.3191, d4, None),
        (INF, 0.5, None),  # 5
        (10.7147, 1.2317, 1.7725),
        (-202.6535, 2.72, None),
        (15.4248, 1.6245, 1.883),
        (-7.0963, 0.1988, None),
        (-6.0819, 0.8, 1.84666),  # 10
        (59.2972, d11, None),
        (15.5725, 0.8, 1.54814),
        (5.7769, d13, None),
        (13.2623, 1.9556, 1.883),
        (-40.0039, 0.1998, None),  # 15
        (INF, 1.6, 1.51633),
        (INF, 1.6, 1.51633),
        (INF, 0.4, None),
        (INF, 0.75, 1.51633),
        (INF, 1.1663, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6163410A/embodiment-8")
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
