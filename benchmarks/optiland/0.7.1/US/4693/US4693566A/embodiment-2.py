"""Zoom lens, 14 elements, 77.25 to 145.5 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d24
    1: (32.69, 1.593, 11.503, 45.11876),
    2: (20.946, 19.056, 5.784, 45.11778),
    3: (5.343, 31.173, 9.271, 45.11659),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (139.767, 6.94, 1.62041),  # 1
        (-324.099, 0.52, None),
        (108.578, 7.18, 1.62041),
        (-280.169, 3.47, 1.7552),
        (200.413, d5, None),  # 5
        (-229.387, 2.25, 1.50378),
        (48.789, 5.95, None),
        (-57.655, 2.08, 1.48749),
        (46.932, 4.0, 1.80518),
        (106.979, d10, None),  # 10
        (81.978, 2.58, 1.84666),
        (53.598, 6.25, 1.57135),
        (-261.852, d13, None),
        (49.787, 5.06, 1.617),
        (-2303.221, 0.5, None),  # 15
        (49.021, 8.09, 1.617),
        (-41.014, 2.12, 1.79952),
        (44.219, 20.68, None),
        (230.521, 5.03, 1.66892),
        (-41.385, 10.14, None),  # 20
        (-30.13, 2.37, 1.66892),
        (-811.531, 1.27, None),
        (89.995, 3.97, 1.6968),
        (444.145, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4693566A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[13:24]))
out["f_g3"] = focal_length(build(table[18:24]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
