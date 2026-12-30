"""Zoom lens, 10 elements, 76.5 to 147 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16, d19
    1: (4.3, 20.406, 25.083, 36.496951),
    2: (20.373, 13.716, 15.7, 52.567374),
    3: (45.789, 2.5, 1.5, 77.979981),
}


def rows(d4, d10, d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.502, 1.8, 1.80518),  # 1
        (41.451, 1.0, None),
        (41.809, 4.5, 1.6783),
        (1721.169, d4, None),
        (-29.82, 1.4, 1.689),  # 5
        (68.435, 1.88, None),
        (-53.694, 1.544, 1.5231),
        (303.103, 0.25, None),
        (99.882, 3.5, 1.807),
        (-35.187, d10, None),  # 10
        (-409.073, 2.5, 1.4952),
        (-53.69, 0.12, None),
        (83.235, 4.8, 1.51728),
        (-32.629, 0.6, None),
        (-31.839, 1.5, 1.84666),  # 15
        (-54.717, d16, None),
        (-282.303, 3.3, 1.67339),
        (-47.153, 1.8, 1.6779),
        (58.792, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-13")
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
