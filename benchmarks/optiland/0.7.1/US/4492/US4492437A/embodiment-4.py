"""Zoom lens, 14 elements, 292.5 to 102.5 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d22
    1: (46.98, 1.35, 11.5, 96.813057),
    2: (29.929, 28.091, 1.811, 96.808296),
    3: (2.5, 43.093, 14.237, 96.808426),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (110.941, 5.3, 1.4952),  # 1
        (-326.449, 0.15, None),
        (101.109, 6.3, 1.48749),
        (-537.135, 2.3, 1.80518),
        (339.697, d5, None),  # 5
        (-2873.067, 4.0, 1.80518),
        (-50.263, 1.4, 1.61272),
        (60.007, 4.0, None),
        (-50.145, 1.4, 1.6968),
        (156.528, d10, None),  # 10
        (204.337, 5.0, 1.58913),
        (-30.676, 1.3, 1.8075),
        (-58.282, d13, None),
        (175.703, 3.827, 1.5168),
        (-67.854, 1.562, 1.80518),  # 15
        (-107.607, 43.081, None),
        (102.208, 1.289, 1.76182),
        (92.92, 3.896, 1.58913),
        (-370.621, 0.5, None),
        (84.751, 3.0, 1.80518),  # 20
        (211.613, 1.0, 1.7003),
        (39.027, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4492437A/embodiment-4")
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
