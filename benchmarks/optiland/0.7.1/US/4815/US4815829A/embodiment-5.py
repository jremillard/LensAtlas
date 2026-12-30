"""Zoom lens, 12 elements, 72.33 to 192.74 mm, f/3.51 to 5.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d22
    1: (2.01, 24.85, 47.55568),
    2: (25.27, 13.58, 55.66467),
    3: (38.02, 1.0, 71.39248),
}


def rows(d3, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (86.951, 2.55, 1.7552),  # 1
        (44.172, 10.5, 1.61484),
        (-281.699, d3, None),
        (-82.6, 1.82, 1.713),
        (81.394, 0.72, None),  # 5
        (116.637, 4.8, 1.7847),
        (-56.462, 0.176, None),
        (-103.265, 1.7, 1.713),
        (63.401, 3.91, None),
        (-36.151, 1.7, 1.713),  # 10
        (-83.899, d11, None),
        (-141.456, 3.6, 1.713),
        (-72.255, 0.1, None),
        (61.298, 6.5, 1.51633),
        (-39.63, 1.8, 1.7847),  # 15
        (-173.788, 0.3, None),
        (31.344, 4.5, 1.48749),
        (105.675, 29.41, None),
        (59.322, 6.0, 1.61293),
        (-132.338, 5.77, None),  # 20
        (-24.874, 1.7, 1.7725),
        (-96.444, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815829A/embodiment-5")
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
