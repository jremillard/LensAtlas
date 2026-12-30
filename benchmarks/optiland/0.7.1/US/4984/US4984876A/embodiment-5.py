"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (10.986, 2.9, 1.871245),
    2: (6.035, 9.199, 1.871276),
    3: (1.0, 12.498, 1.871429),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.257, 1.3, 1.84666),  # 1
        (17.622, 1.2, None),
        (22.411, 4.0, 1.713),
        (-93.886, d4, None),
        (-92.158, 1.0, 1.713),  # 5
        (8.784, 1.7, None),
        (8.968, 2.3, 1.84666),
        (10.778, d8, None),
        (INF, 1.5, None),
        (9.969, 3.5, 1.78831),  # 10
        (-40.726, 2.2, None),
        (-11.211, 3.4, 1.84666),
        (12.178, 0.8, None),
        (88.258, 3.2, 1.78831),
        (-11.86, 0.1, None),  # 15
        (11.261, 3.1, 1.78831),
        (38.959, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-5")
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
