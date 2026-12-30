"""Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14, d17, d23
    1: (42.42, 4.2, 18.78, 38.401821),
    2: (14.56, 11.51, 11.47, 45.600831),
    3: (0.8, 21.48, 1.5, 55.356026),
}


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 1.7, 1.7725),  # 1
        (46.512, 6.2, None),
        (419.342, 6.22, 1.80741),
        (-74.038, 0.12, None),
        (-216.486, 1.6, 1.7725),  # 5
        (33.619, 1.8, None),
        (31.816, 3.0, 1.84666),
        (43.525, d8, None),
        (36.866, 1.1, 1.834),
        (18.475, 7.8, 1.6968),  # 10
        (-35.926, 1.1, 1.75),
        (-105.234, 0.12, None),
        (30.137, 2.6, 1.618),
        (82.003, d14, None),
        (-110.161, 2.2, 1.80518),  # 15
        (-25.752, 1.0, 1.7495),
        (37.69, d17, None),
        (140.406, 4.8, 1.671),
        (-33.731, 0.12, None),
        (198.465, 3.2, 1.67),  # 20
        (-73.957, 2.31, None),
        (-27.272, 1.4, 1.7552),
        (-147.561, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4591235A/embodiment-4")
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
