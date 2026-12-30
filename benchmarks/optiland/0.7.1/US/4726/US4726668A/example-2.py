"""Compact camera zoom, 40 to 60 mm, F/4.5, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (0.94, 26.55, 5.05669),
    2: (10.7, 12.47, 19.116778),
}


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (23.28, 6.3, 1.64),  # 1
        (2446.53, 0.82, None),
        (-245.56, 1.03, 1.84666),
        (328.42, d4, None),
        (-25.77, 1.49, 1.7552),  # 5
        (89.82, 1.31, None),
        (-22.38, 3.77, 1.7725),
        (-17.87, 1.25, None),
        (30.52, 1.26, 1.6935),
        (-96.84, d10, None),  # 10
        (-14.03, 1.12, 1.6968),
        (-31.502, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726668A/example-2")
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
