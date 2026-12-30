"""Zoom lens, 20 elements, 9.26 to 134 mm, f/1.6 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d8, d16, d19, d35
    1: (0.7, 42.4, 7.2, 39.65208),
    2: (29.2, 10.2, 10.8, 39.69738),
    3: (42.5, 3.1, 4.6, 39.85233),
}


def rows(d8, d16, d19, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (-536.35, 2.4, 1.7847),  # 1
        (104.92, 6.9, None),
        (179.11, 9.4, 1.59319),
        (-141.55, 0.2, None),
        (76.4, 9.5, 1.59319),  # 5
        (-733.73, 0.2, None),
        (53.6, 6.9, 1.59319),
        (123.34, d8, None),
        (43.5, 1.0, 1.87739),
        (17.1, 3.3, None),  # 10
        (84.82, 0.9, 1.84042),
        (20.74, 2.2, 1.80518),
        (40.08, 3.4, None),
        (-17.81, 0.9, 1.84042),
        (22.7, 3.8, 1.86074),  # 15
        (-48.56, d16, None),
        (-24.82, 0.9, 1.77279),
        (30.77, 3.6, 1.86074),
        (382.09, d19, None),
        (-91.8, 5.1, 1.48749),  # 20
        (-26.3, 0.2, None),
        (230.0, 5.5, 1.44679),
        (-42.18, 0.2, None),
        (43.5, 7.9, 1.49782),
        (-47.37, 0.3, None),  # 25
        (-43.37, 1.5, 1.84042),
        (-1059.38, 39.7, None),
        (103.0, 2.0, 1.87739),
        (42.84, 8.7, 1.4645),
        (-38.79, 0.2, None),  # 30
        (296.66, 2.0, 1.87739),
        (26.0, 7.0, 1.4645),
        (-101.8, 0.2, None),
        (27.45, 4.6, 1.51118),
        (311.0, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4634237A/embodiment-1")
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
out["f_g1"] = focal_length(build(table[0:8]))
out["f_g2"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
