"""Compact camera zoom, 40 to 60 mm, F/4.5, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (0.94, 25.17, 5.09799),
    2: (10.7, 11.09, 19.172892),
}


def rows(d3, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (26.02, 6.61, 1.755),  # 1
        (-188.79, 0.88, 1.84666),
        (113.33, d3, None),
        (-46.03, 1.49, 1.7552),
        (409.48, 1.36, None),  # 5
        (-19.36, 5.1, 1.7725),
        (-20.98, 1.98, None),
        (43.71, 2.22, 1.6935),
        (-74.73, d9, None),
        (-16.442, 1.2, 1.7725),  # 10
        (-39.541, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726668A/example-1")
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
