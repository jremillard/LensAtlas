"""Zoom lens, 24 elements, 24 to 275 mm, f/1.8 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d20, d31, d42
    1: (1.79, 122.32, 5.6, 42.33, 16.61778),
    2: (52.73, 59.51, 17.48, 44.59, 14.35033),
    3: (92.1, 12.65, 24.97, 46.01, 12.92412),
    4: (115.14, 9.16, 5.42, 42.3, 16.60552),
}


def rows(d9, d17, d20, d31, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (352.266, 4.5, 1.7481),  # 1
        (110.236, 4.65, None),
        (115.512, 18.0, 1.49782),
        (-548.612, 16.811, None),
        (199.992, 13.0, 1.49782),  # 5
        (-311.542, 4.5, 1.80218),
        (590.405, 0.2, None),
        (190.078, 11.5, 1.59319),
        (-415.671, d9, None),
        (64.81, 3.5, 1.713),  # 10
        (51.096, 6.5, None),
        (-327.215, 5.0, 1.62004),
        (-55.12, 1.8, 1.59319),
        (52.296, 8.0, None),
        (-49.009, 1.8, 1.59319),  # 15
        (56.889, 5.5, 1.75692),
        (913.053, d17, None),
        (-76.034, 2.2, 1.76684),
        (87.685, 5.5, 1.7847),
        (-852.732, d20, None),  # 20
        (-365.838, 7.2, 1.44679),
        (-57.422, 0.2, None),
        (186.089, 6.8, 1.44679),
        (-116.984, 0.2, None),
        (91.164, 11.0, 1.49782),  # 25
        (-69.946, 2.5, 1.80454),
        (-2036.572, 0.2, None),
        (49.612, 10.5, 1.55115),
        (-302.205, 8.553, None),
        (-239.314, 2.4, 1.79668),  # 30
        (49.66, d31, None),
        (-51.041, 2.2, 1.6968),
        (-94.745, 6.5, 1.49782),
        (-44.2, 0.2, None),
        (167.722, 2.5, 1.72),  # 35
        (44.335, 1.5, None),
        (46.194, 11.0, 1.49782),
        (-90.497, 0.2, None),
        (67.498, 6.0, 1.49782),
        (-494.287, 5.0, None),  # 40
        (INF, 69.0, 1.60881),
        (INF, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4765722A/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
