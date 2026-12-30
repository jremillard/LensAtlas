"""Zoom lens, 14 elements, 80 to 200 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d24
    1: (4.2245, 50.4264, 25.317, 39.497267),
    2: (51.0442, 25.6447, 3.279, 39.49727),
    3: (69.772, 0.863, 9.3328, 39.497345),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (164.0, 2.7, 1.7552),  # 1
        (105.11, 10.5, 1.50032),
        (-425.427, 0.2, None),
        (160.0, 5.0, 1.50032),
        (405.897, d5, None),  # 5
        (-300.0, 1.6, 1.78797),
        (80.9, 9.0, 1.7552),
        (-66.99, 1.45, 1.58144),
        (90.0, 6.6, None),
        (-80.0, 1.8, 1.58913),  # 10
        (346.871, d11, None),
        (200.0, 7.0, 1.67025),
        (-65.33, 1.45, 1.80518),
        (-149.632, d14, None),
        (45.478, 5.5, 1.78797),  # 15
        (228.65, 6.0, None),
        (-369.2, 4.5, 1.80411),
        (-89.55, 1.5, None),
        (-81.538, 2.0, 1.7552),
        (160.5, 49.6, None),  # 20
        (-24.2, 2.4, 1.56965),
        (-46.67, 0.2, None),
        (85.0, 5.0, 1.70154),
        (-182.275, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468097A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
