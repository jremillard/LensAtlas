"""Compact camera zoom, 40 to 70 mm, F/4.5, example 7. Optiland 0.7.1.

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
    1: (0.94, 25.93, 5.630436),
    2: (12.98, 10.66, 20.92063),
}


def rows(d3, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (26.88, 6.83, 1.755),  # 1
        (-162.44, 0.96, 1.84666),
        (133.52, d3, None),
        (-28.47, 3.18, 1.7552),
        (-113.09, 0.73, None),  # 5
        (-24.69, 6.19, 1.7725),
        (-22.95, 0.55, None),
        (69.06, 1.44, 1.6935),
        (-60.97, d9, None),
        (-16.69, 1.18, 1.7725),  # 10
        (-61.46, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726668A/example-7")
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
