"""Zoom lens, 7 elements, 36 to 68 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (38.962, 44.252536),
    2: (16.732, 53.073118),
    3: (0.557, 65.196157),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (53.889, 2.2, 1.7495),  # 1
        (25.69, 8.03, None),
        (313.691, 2.5, 1.6968),
        (41.912, 3.58, None),
        (36.338, 3.85, 1.7618),  # 5
        (96.561, d6, None),
        (41.575, 5.43, 1.6968),
        (-147.457, 0.2, None),
        (25.664, 4.1, 1.6779),
        (88.569, 4.54, None),  # 10
        (-87.097, 3.52, 1.78472),
        (20.811, 6.29, None),
        (178.809, 4.01, 1.56732),
        (-29.038, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4579428A/example-1")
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
