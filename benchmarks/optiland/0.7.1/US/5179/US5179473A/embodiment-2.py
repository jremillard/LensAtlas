"""Zoom projection lens, 9 elements, 67.53 to 121.55 mm, f/3.13 to 4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (50.35, 122.933459),
    2: (18.33, 145.382878),
    3: (0.54, 167.83245),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (305.877, 3.2, 1.51825),  # 1
        (-305.877, 0.15, None),
        (46.808, 2.4, 1.71615),
        (29.83, 11.9, None),
        (-59.391, 2.0, 1.72341),  # 5
        (104.139, 0.5, None),
        (63.525, 4.3, 1.70443),
        (-347.662, d8, None),
        (164.553, 4.4, 1.69979),
        (-93.213, 1.87, None),  # 10
        (-48.941, 2.2, 1.51977),
        (-96.441, 23.1, None),
        (-57.136, 4.5, 1.76859),
        (242.797, 1.54, None),
        (-399.533, 5.15, 1.72341),  # 15
        (-60.255, 0.15, None),
        (302.634, 7.4, 1.71615),
        (-69.357, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179473A/embodiment-2")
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
