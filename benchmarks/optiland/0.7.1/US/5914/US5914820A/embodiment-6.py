"""Zoom lens, 12 elements, 72.5 to 48.3 mm, f/3 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d15, d24
    1: (4.0, 22.286, 8.0, 8.709688),
    2: (17.378, 11.254, 16.0, 8.709099),
    3: (33.322, 2.5, 20.0, 8.708316),
}


def rows(d4, d9, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (288.002, 3.0, 1.67),  # 1
        (38.467, 9.0, None),
        (43.775, 6.0, 1.74),
        (57.39, d4, None),
        (147.083, 6.0, 1.62041),  # 5
        (-220.402, 1.0, None),
        (91.196, 6.0, 1.62041),
        (-48.341, 2.0, 1.84666),
        (-100.812, d9, None),
        (51.843, 5.0, 1.77551),  # 10
        (-747.669, 2.0, None),
        (2562.985, 2.0, 1.5168),
        (35.108, 8.0, None),
        (-53.142, 3.0, 1.58144),
        (60.025, d15, None),  # 15
        (-114.822, 7.0, 1.62041),
        (-47.857, 0.1, None),
        (407.03, 12.0, 1.62041),
        (-40.074, 2.0, 1.7552),
        (-105.152, 0.1, None),  # 20
        (82.741, 8.0, 1.62041),
        (-596.403, 5.0, None),
        (INF, 40.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-6")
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
