"""Zoom lens, 11 elements, 24.7 to 48.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10, d21
    1: (22.11, 37.728527),
    2: (2.41, 60.384899),
}


def rows(d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (165.691, 1.7, 1.59551),  # 1
        (35.91, 3.25, None),
        (77.409, 4.62, 1.65016),
        (-191.023, 0.1, None),
        (54.535, 1.6, 1.697),  # 5
        (16.779, 5.86, None),
        (833.168, 1.4, 1.6779),
        (25.082, 2.31, None),
        (24.201, 3.18, 1.69895),
        (122.814, d10, None),  # 10
        (49.452, 2.87, 1.56873),
        (-76.259, 0.1, None),
        (33.414, 2.18, 1.51633),
        (38.051, 0.37, None),
        (20.451, 8.4, 1.64769),  # 15
        (-18.192, 3.53, 1.80518),
        (18.116, 2.54, None),
        (-204.73, 2.79, 1.5263),
        (-22.484, 0.1, None),
        (-63.841, 1.79, 1.54072),  # 20
        (-33.959, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4406523A/example-2")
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
