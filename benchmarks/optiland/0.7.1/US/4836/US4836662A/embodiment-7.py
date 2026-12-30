"""Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (1.501, 25.912, 49.089654),
    2: (14.969, 12.445, 67.434151),
    3: (26.416, 0.998, 92.522427),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (98.03, 2.3, 1.80518),  # 1
        (49.206, 9.0, 1.62374),
        (-217.81, d3, None),
        (-785.453, 5.01, 1.7618),
        (-34.617, 1.5, 1.6516),  # 5
        (63.1, 5.57, None),
        (-37.019, 1.28, 1.744),
        (-240.28, d8, None),
        (211.096, 7.05, 1.65844),
        (-29.039, 1.5, 1.78472),  # 10
        (-70.499, 0.1, None),
        (35.714, 6.5, 1.51741),
        (-434.751, 1.2, None),
        (-164.868, 2.0, 1.80518),
        (901.042, 30.44, None),  # 15
        (80.736, 2.91, 1.7495),
        (-115.426, 7.4, None),
        (-30.425, 1.18, 1.744),
        (-135.183, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836662A/embodiment-7")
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
