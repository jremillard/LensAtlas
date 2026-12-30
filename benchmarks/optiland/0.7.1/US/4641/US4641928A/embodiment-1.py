"""Zoom lens, 14 elements, 100 to 300 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d24
    1: (1.832, 38.297, 27.493, 59.17604),
    2: (61.287, 0.476, 5.86, 59.174679),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (138.082, 2.0, 1.7552),  # 1
        (78.651, 9.8, 1.48749),
        (-3525.0, 0.2, None),
        (114.236, 7.2, 1.48749),
        (-880.949, d5, None),  # 5
        (-900.12, 3.2, 1.7552),
        (-88.996, 1.25, 1.77279),
        (61.688, 5.3, None),
        (-65.175, 1.25, 1.6516),
        (50.99, 4.1, 1.80518),  # 10
        (277.551, d11, None),
        (167.997, 7.0, 1.67003),
        (-39.623, 1.0, 1.80518),
        (-90.872, d14, None),
        (51.82, 5.5, 1.6935),  # 15
        (301.883, 5.5, None),
        (-200.049, 4.0, 1.50137),
        (-75.908, 2.0, None),
        (-82.508, 2.4, 1.7552),
        (-1103.51, 60.5, None),  # 20
        (-27.353, 2.5, 1.79668),
        (-49.162, 0.2, None),
        (130.036, 4.0, 1.62004),
        (-141.516, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4641928A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
