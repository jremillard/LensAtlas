"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d21
    1: (18.641, 14.89424),
    2: (2.758, 21.276),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (42.243, 1.5, 1.6935),  # 1
        (15.697, 5.118, None),
        (17.879, 2.251, 1.69895),
        (33.97, 1.353, None),
        (-108.969, 2.3, 1.62299),  # 5
        (57.546, d6, None),
        (330.2, 1.5, 1.84666),
        (40.666, 2.794, 1.7725),
        (-59.947, 0.366, None),
        (34.395, 2.071, 1.834),  # 10
        (79.699, 0.2, None),
        (15.959, 5.777, 1.804),
        (81.623, 1.734, None),
        (320.194, 1.4, 1.84666),
        (15.011, 2.271, None),  # 15
        (22.816, 1.4, 1.7552),
        (12.512, 3.584, None),
        (21.008, 3.665, 1.8061),
        (-41.448, 0.752, None),
        (-18.387, 2.0, 1.62004),  # 20
        (-27.652, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-2")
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
