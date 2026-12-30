"""Zoom lens, 12 elements, 9.111 to 71.784 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 38.8934, 6.3241, 4.481855),
    2: (23.9493, 16.4476, 1.5942, 9.210313),
    3: (38.8934, 1.5, 2.5239, 8.283022),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (73.7539, 2.0, 1.81264),  # 1
        (45.5015, 6.7348, 1.57098),
        (5906.5945, 0.1, None),
        (37.5124, 4.7882, 1.57098),
        (85.2972, d5, None),  # 5
        (92.0724, 1.2, 1.60548),
        (10.8422, 6.7907, None),
        (-22.5869, 1.2, 1.60548),
        (43.6931, 0.15, None),
        (24.6146, 5.0, 1.84281),  # 10
        (85.1768, d11, None),
        (INF, 1.0, None),
        (121.6395, 2.5, 1.6052),
        (-40.0294, 0.15, None),
        (19.911, 6.5, 1.6052),  # 15
        (-249.2357, 2.577, None),
        (-42.627, 1.0, 1.85504),
        (75.3501, d18, None),
        (35.5656, 6.5006, 1.67158),
        (16.8551, 1.3634, None),  # 20
        (45.5948, 2.5, 1.6052),
        (-34.5358, 0.8734, None),
        (15.7466, 6.5, 1.6052),
        (44.1299, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-1")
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
