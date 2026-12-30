"""Zoom lens, 9 elements, 35.998 to 78.024 mm, f/3.6 to 7.8. Optiland 0.7.1.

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

POSITIONS = {  # d11, d17
    1: (10.1505, 9.390078),
    2: (4.5747, 27.159763),
    3: (1.4605, 48.669105),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.72, 3.3, 1.53172),  # 1
        (31.974, 2.05, None),
        (-25.324, 1.7, 1.79668),
        (13.392, 0.37, None),
        (16.525, 5.5, 1.51823),  # 5
        (-31.803, 0.2, None),
        (27.072, 4.6, 1.53172),
        (-10.87, 1.7, 1.80458),
        (-15.406, 2.5868, None),
        (135.651, 1.3, 1.5186),  # 10
        (-135.651, d11, None),
        (-34.578, 2.8, 1.80458),
        (-15.527, 1.8, None),
        (-14.559, 1.0, 1.80458),
        (-39.036, 2.6, None),  # 15
        (-13.855, 1.2, 1.6968),
        (-66.874, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998808A/example-7")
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
