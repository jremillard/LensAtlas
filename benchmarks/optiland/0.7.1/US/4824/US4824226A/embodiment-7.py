"""Zoom lens, 14 elements, 9.25 to 52.5 mm, f/1.68 to 2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.999, 24.262, 1.656, 7.066894),
    2: (13.551, 10.056, 3.31, 7.067141),
    3: (21.217, 4.2, 1.5, 7.0668),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (109.10718, 1.3, 1.80518),  # 1
        (36.41112, 5.5, 1.5168),
        (-64.90645, 0.1, None),
        (26.50369, 3.3, 1.713),
        (71.87697, d5, None),  # 5
        (237.23442, 0.9, 1.7725),
        (12.66557, 2.6, None),
        (-15.60426, 0.8, 1.713),
        (15.60426, 2.8, 1.80518),
        (-156.08413, d10, None),  # 10
        (-19.26521, 0.9, 1.805),
        (-171.73288, d12, None),
        (-643.67461, 3.3, 1.67),
        (-20.88796, 0.1, None),
        (45.26626, 3.0, 1.691),  # 15
        (-45.26626, 0.2, None),
        (INF, 5.0, 1.5168),
        (INF, 1.5, None),
        (INF, 2.5, None),
        (24.41512, 2.8, 1.713),  # 20
        (82.56527, 2.1, None),
        (-20.78909, 0.8, 1.80518),
        (-86.41033, 8.0, None),
        (INF, 3.0, 1.691),
        (-24.72725, 0.3, None),  # 25
        (23.41492, 0.95, 1.80518),
        (12.22804, 3.2, None),
        (19.35767, 3.3, 1.691),
        (-125.57673, 5.14, None),
        (INF, 5.3, 1.5168),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824226A/embodiment-7")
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
