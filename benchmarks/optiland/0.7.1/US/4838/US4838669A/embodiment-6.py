"""Zoom lens, 8 elements, 36 to 67.9 mm, f/4.5 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d11, d17
    1: (10.827, 6.996227),
    2: (5.474, 20.359817),
    3: (1.845, 37.447132),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (18.418, 2.62, 1.744),  # 1
        (47.413, 1.6, None),
        (-20.759, 1.57, 1.8044),
        (19.264, 0.84, None),
        (27.319, 6.29, 1.56873),  # 5
        (-20.402, 0.15, None),
        (43.589, 2.75, 1.56873),
        (-23.748, 0.5, None),
        (-50.103, 1.63, 1.713),
        (-63.01, 1.5, None),  # 10
        (INF, d11, None),
        (325.39, 3.88, 1.53172),
        (-16.879, 0.19, None),
        (-26.717, 1.2, 1.741),
        (87.199, 4.68, None),  # 15
        (-11.175, 1.75, 1.72916),
        (-26.861, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-6")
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
