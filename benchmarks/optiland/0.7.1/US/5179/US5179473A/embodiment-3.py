"""Zoom projection lens, 9 elements, 64.38 to 122.31 mm, f/3.13 to 4.02. Optiland 0.7.1.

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
    1: (69.27, 122.785514),
    2: (22.84, 144.253156),
    3: (-1.6, 165.724214),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (127.181, 3.65, 1.51825),  # 1
        (1675.586, 0.15, None),
        (53.831, 2.4, 1.71615),
        (31.903, 13.38, None),
        (-75.273, 2.0, 1.72341),  # 5
        (97.047, 0.15, None),
        (61.114, 5.0, 1.70443),
        (-484.365, d8, None),
        (141.192, 4.5, 1.69979),
        (-99.292, 1.44, None),  # 10
        (-56.75, 5.0, 1.51977),
        (-155.115, 21.35, None),
        (-53.441, 5.0, 1.76859),
        (256.296, 1.46, None),
        (-393.012, 8.45, 1.72341),  # 15
        (-59.587, 0.15, None),
        (310.345, 6.85, 1.71615),
        (-74.5, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179473A/embodiment-3")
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
