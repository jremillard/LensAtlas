"""Zoom lens, 8 elements, 21.7 to 11.2 mm, f/1.72 to 1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (12.879, 3.3, 2.346402),
    2: (6.587, 9.815, 2.346197),
    3: (1.0, 12.801, 2.346085),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.778, 1.4, 1.84666),  # 1
        (19.455, 1.5, None),
        (25.369, 3.8, 1.6968),
        (-92.901, d4, None),
        (-69.237, 1.1, 1.6968),  # 5
        (10.184, 1.9, None),
        (10.012, 2.3, 1.84666),
        (11.66, d8, None),
        (INF, 1.5, None),
        (11.651, 4.3, 1.7725),  # 10
        (-34.395, 3.2, None),
        (-10.2, 6.5, 1.84666),
        (16.579, 0.8, None),
        (86.928, 3.3, 1.7725),
        (-13.784, 0.1, None),  # 15
        (12.794, 3.9, 1.7725),
        (154.764, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-8")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
