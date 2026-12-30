"""Zoom lens, 15 elements, 28.8 to 102 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d18, d23
    1: (29.49, 3.4, 19.0, 56.29766),
    2: (9.91, 18.28, 10.2, 65.09345),
    3: (0.8, 40.44, 1.0, 74.29961),
}


def rows(d7, d13, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (82.172, 2.2, 1.7725),  # 1
        (31.737, 13.5, None),
        (-97.886, 4.5, 1.8075),
        (-53.394, 0.12, None),
        (-93.887, 2.0, 1.5168),  # 5
        (22.883, 6.5, 1.84666),
        (34.221, d7, None),
        (31.408, 1.5, 1.84666),
        (19.904, 11.0, 1.58913),
        (-46.38, 1.5, 1.84666),  # 10
        (-87.558, 0.12, None),
        (37.71, 3.6, 1.618),
        (111.66, d13, None),
        (-125.384, 3.5, 1.80518),
        (-26.547, 1.1, 1.7495),  # 15
        (286.185, 1.5, None),
        (-49.005, 1.1, 1.7725),
        (84.645, d18, 1.0),
        (-2177.9, 4.0, 1.5168),
        (-33.967, 0.12, None),  # 20
        (62.142, 7.0, 1.5168),
        (-25.886, 1.4, 1.85026),
        (-52.697, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4591235A/embodiment-6")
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
out["f_g1"] = focal_length(build(table[0:7]))
out["f_g2"] = focal_length(build(table[7:13]))
out["f_g3"] = focal_length(build(table[13:18]))
out["f_g4"] = focal_length(build(table[18:23], front=1.0))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
