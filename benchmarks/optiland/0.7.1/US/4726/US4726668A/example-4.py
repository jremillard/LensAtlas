"""Compact camera zoom, 40 to 60 mm, F/4.5, example 4. Optiland 0.7.1.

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
    1: (0.97, 25.3, 5.076901),
    2: (10.7, 11.2, 19.259342),
}


def rows(d3, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (25.61, 6.93, 1.755),  # 1
        (-140.19, 1.1, 1.84666),
        (106.68, d3, None),
        (-54.72, 1.5, 1.7552),
        (853.7, 1.1, None),  # 5
        (-19.43, 6.26, 1.7725),
        (-20.99, 1.55, None),
        (42.47, 0.71, 1.6935),
        (-136.78, d9, None),
        (-15.924, 1.17, 1.7725),  # 10
        (-36.761, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726668A/example-4")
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
