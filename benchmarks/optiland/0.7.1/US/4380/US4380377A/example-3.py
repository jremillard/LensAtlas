"""Zoom lens, 12 elements, 70.13 to 207.58 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (1.06, 39.07, 13.44, 42.398959),
    2: (25.69, 24.84, 3.05, 42.385707),
    3: (39.93, 0.46, 13.18, 42.396124),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (173.058, 2.8, 1.80518),  # 1
        (72.287, 6.6, 1.61272),
        (-519.949, 0.2, None),
        (85.883, 4.7, 1.61272),
        (1980.009, d5, None),  # 5
        (469.026, 1.5, 1.713),
        (40.848, 4.2, None),
        (-46.589, 1.5, 1.713),
        (43.733, 3.4, 1.84666),
        (1809.546, d10, None),  # 10
        (70.413, 1.5, 1.80518),
        (37.97, 5.8, 1.55963),
        (-108.476, d13, None),
        (37.23, 4.5, 1.6425),
        (235.372, 7.3, None),  # 15
        (-213.357, 2.0, 1.80518),
        (625.449, 44.75, None),
        (-20.642, 2.0, 1.8061),
        (-33.727, 0.3, None),
        (105.767, 3.5, 1.59551),  # 20
        (-154.221, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380377A/example-3")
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
