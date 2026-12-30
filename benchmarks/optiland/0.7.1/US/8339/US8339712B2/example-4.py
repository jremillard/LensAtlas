"""Zoom lens, 17 elements, 81.5 to 392 mm, f/4.7 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d26, d29
    1: (1.0, 65.91, 7.37, 38.09, 26.83, 54.991804),
    2: (32.52, 26.19, 15.57, 29.93, 25.29, 64.704785),
    3: (51.64, 1.03, 21.61, 44.81, 1.61, 73.542737),
}


def rows(d5, d13, d18, d21, d26, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (149.7243, 2.5, 1.79504),  # 1
        (87.6167, 10.0, 1.49782),
        (-766.3399, 0.2, None),
        (80.4609, 9.0, 1.49782),
        (1010.7373, d5, None),  # 5
        (171.2447, 2.8, 1.79952),
        (39.8614, 3.8, None),
        (51.817, 1.6, 1.6779),
        (39.465, 3.7, 1.79504),
        (67.3033, 4.7, None),  # 10
        (-69.4371, 1.9, 1.6968),
        (44.2653, 3.6, 1.7847),
        (222.7146, d13, None),
        (119.968, 3.1, 1.7725),
        (639.3796, 0.2, None),  # 15
        (58.2905, 5.6, 1.49782),
        (-128.545, 2.2, 1.80809),
        (-422.5145, d18, None),
        (-103.3774, 2.0, 1.48749),
        (2465.6583, 3.0, None),  # 20
        (INF, d21, None),
        (209.8911, 4.0, 1.48749),
        (-75.5934, 0.1, None),
        (63.1794, 6.0, 1.48749),
        (-50.5413, 1.2, 1.834),  # 25
        (-240.6249, d26, None),
        (-103.5005, 3.5, 1.80518),
        (-37.232, 1.1, 1.795),
        (116.4975, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8339712B2/example-4")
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
