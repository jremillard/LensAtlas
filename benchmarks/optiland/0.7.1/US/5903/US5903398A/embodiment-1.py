"""Zoom lens, embodiment 1, f/4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d16, d22
    1: (1.251, 20.673, 18.998, 37.496),
    2: (20.396, 13.758, 18.234, 45.175),
    3: (39.663, 1.282, 19.005, 56.88),
}


def rows(d3, d8, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (82.78, 1.5, 1.80518),  # 1
        (43.938, 5.28, 1.65844),
        (-337.053, d3, None),
        (1422.876, 1.0, 1.63854),
        (19.632, 3.72, 1.80518),  # 5
        (47.092, 2.58, None),
        (-47.367, 1.0, 1.7725),
        (113.795, d8, None),
        (87.857, 3.27, 1.48749),
        (-60.0, 0.15, None),  # 10
        (47.37, 4.48, 1.5168),
        (-47.544, 1.0, 1.80518),
        (833.769, 0.15, None),
        (38.803, 2.78, 1.48749),
        (336.359, 1.5, None),  # 15
        (INF, d16, None),
        (INF, 12.45, None),
        (71.42, 3.69, 1.64769),
        (-33.154, 1.1, 1.63854),
        (-126.313, 2.29, None),  # 20
        (-24.186, 1.1, 1.7725),
        (-141.403, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5903398A/embodiment-1")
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
