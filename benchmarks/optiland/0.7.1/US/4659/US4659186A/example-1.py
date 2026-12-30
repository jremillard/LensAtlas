"""Zoom lens, 6 elements, 40 to 60 mm, f/4.5 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (24.24, 2.838905),
    2: (18.24, 16.171104),
    3: (14.24, 29.506563),
}


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (26.53, 1.48, 1.755),  # 1
        (231.72, 1.2, None),
        (-18.35, 4.98, 1.7495),
        (51.56, 0.79, None),
        (-1885.34, 1.74, 1.6968),  # 5
        (-28.31, 0.15, None),
        (362.79, 3.62, 1.6968),
        (-21.28, d8, None),
        (-19.98, 1.0, 1.7725),
        (-451.43, 2.61, None),  # 10
        (-97.15, 5.34, 1.64328),
        (-42.06, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659186A/example-1")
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
