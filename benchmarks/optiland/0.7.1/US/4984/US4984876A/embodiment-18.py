"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.69 to 1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (9.639, 2.7, 1.5, 2.0, 1.921157),
    2: (4.56, 7.779, 1.581, 1.919, 1.920743),
    3: (1.0, 11.339, 1.905, 1.595, 1.920683),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (22.523, 1.3, 1.84666),  # 1
        (16.313, 1.4, None),
        (22.834, 4.0, 1.713),
        (-73.034, d4, None),
        (-74.054, 1.0, 1.713),  # 5
        (8.398, 1.9, None),
        (8.527, 2.2, 1.84666),
        (9.738, d8, None),
        (INF, d9, None),
        (10.039, 3.8, 1.78831),  # 10
        (-27.952, 1.7, None),
        (-11.342, 3.1, 1.84666),
        (11.656, 0.9, None),
        (103.09, 2.8, 1.78831),
        (-13.056, 0.1, None),  # 15
        (12.383, 3.7, 1.7725),
        (-1026.032, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-18")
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
