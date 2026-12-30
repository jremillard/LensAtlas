"""Zoom lens for television cameras, 29 elements, 4.84 to 48.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 32
EPD = 0.24  # no value depends on it

POSITIONS = {  # d21, d28, d31, d52
    1: (0.953, 34.959, 13.34, 5.638682),
    2: (28.075, 6.746, 14.43, 5.627084),
    3: (41.298, 6.961, 0.993, 5.555621),
}


def rows(d21, d28, d31, d52):
    """Surfaces 1 to 52: radius, thickness, index."""
    return [
        (61.618, 2.5, 1.816),  # 1
        (32.258, 13.8, None),
        (90.453, 2.1, 1.883),
        (37.911, 16.24, None),
        (-83.292, 1.9, 1.72),  # 5
        (316.238, 0.12, None),
        (76.083, 7.05, 1.80518),
        (-2083.836, 4.19, None),
        (-130.902, 5.41, 1.43985),
        (-60.947, 8.8, None),  # 10
        (1418.646, 1.9, 1.84666),
        (60.567, 0.45, None),
        (65.36, 9.3, 1.5924),
        (-112.656, 0.12, None),
        (239.601, 9.18, 1.497),  # 15
        (-49.807, 1.9, 1.56883),
        (-147.451, 0.12, None),
        (130.967, 7.49, 1.43387),
        (-79.298, 0.12, None),
        (62.414, 4.13, 1.801),  # 20
        (158.091, d21, None),
        (34.539, 0.95, 1.7725),
        (12.34, 5.75, None),
        (-101.586, 0.95, 1.83481),
        (37.709, 2.26, None),  # 25
        (23.032, 3.42, 1.80518),
        (506.863, 1.21, 1.804),
        (57.159, d28, None),
        (-26.931, 0.9, 1.7725),
        (42.68, 2.3, 1.84666),  # 30
        (-286.354, d31, None),
        (INF, 2.65, None),
        (-88.076, 3.7, 1.48749),
        (-42.497, 0.12, None),
        (120.773, 3.4, 1.51742),  # 35
        (-233.644, 0.12, None),
        (112.933, 6.8, 1.60342),
        (-29.637, 1.25, 1.804),
        (-89.759, 34.1, None),
        (31.181, 6.35, 1.48749),  # 40
        (-79.713, 0.12, None),
        (98.758, 4.4, 1.51633),
        (-58.486, 1.3, 1.834),
        (22.02, 2.21, None),
        (31.879, 9.55, 1.48749),  # 45
        (-17.188, 1.25, 1.83481),
        (-45.693, 0.61, None),
        (87.965, 7.1, 1.48749),
        (-27.734, 5.0, None),
        (INF, 30.0, 1.60342),  # 50
        (INF, 16.2, 1.51633),
        (INF, d52, None),  # 52
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5966246A/embodiment-3")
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
out["fg1"] = focal_length(build(table[0:21]))
out["fg1a"] = focal_length(build(table[0:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
