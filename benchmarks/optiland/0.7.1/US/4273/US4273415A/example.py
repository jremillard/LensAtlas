"""Reproduction lens, 7 elements, 1 mm, f/3.5, magnification 1:12 to 1:2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # d3, d5, d12
    1: (0.021, 0.13, 0.7703248),
    2: (0.022, 0.129, 0.7871458),
    3: (0.023, 0.127, 0.8124665),
    4: (0.025, 0.124, 0.8544566),
    5: (0.027, 0.117, 0.9382705),
    6: (0.03, 0.106, 1.185881),
}


def rows(d3, d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (0.311, 0.11, 1.625),  # 1
        (7.784, 0.084, 1.584),
        (0.207, d3, None),
        (0.311, 0.03, 1.685),
        (0.498, d5, None),  # 5
        (-0.912, 0.023, 1.685),
        (-0.622, 0.03, None),
        (-0.181, 0.026, 1.629),
        (-1.243, 0.056, 1.67),
        (-0.23, 0.033, None),  # 10
        (-1.095, 0.033, 1.622),
        (-0.536, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4273415A/example")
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
print(json.dumps(out))
