"""Zoom lens, 11 elements, 27.58 to 55.16 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d13, d21
    1: (0.553, 22.417, 3.697, 31.8633),
    2: (20.553, 2.412, 3.697, 31.86612),
}


def rows(d6, d11, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (97.31, 1.2, 1.62588),  # 1
        (104.653, 2.286, None),
        (-48.675, 1.0, 1.48749),
        (69.259, 0.887, None),
        (366.939, 1.0, 1.48749),  # 5
        (65.182, d6, None),
        (61.071, 4.6, 1.62041),
        (-30.472, 1.0, 1.80518),
        (-50.545, 0.101, None),
        (55.966, 2.5, 1.6779),  # 10
        (-158.229, d11, None),
        (-40.636, 1.0, 1.48749),
        (44.246, d13, None),
        (INF, 7.85, 1.67003),
        (INF, 0.1, None),  # 15
        (24.165, 1.7, 1.72124),
        (-68.689, 4.7, None),
        (-16.716, 1.0, 1.74),
        (28.721, 1.8, None),
        (1181.68, 2.466, 1.6935),  # 20
        (-14.278, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4054371A/table-7")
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
print(json.dumps(out))
