"""Zoom lens, 13 elements, 102.5 to 292 mm, f/4.62 to 5.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d18, d21
    1: (7.8656, 9.1243, 30.5065, 29.499, 38.7204),
    2: (37.2463, 17.6025, 8.5766, 13.57, 68.101),
    3: (58.5971, 12.2821, 5.7116, 0.4045, 89.4519),
}


def rows(d5, d8, d11, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (244.826, 2.0, 1.80218),  # 1
        (60.389, 7.5, 1.49782),
        (-477.858, 0.2, None),
        (64.724, 7.2, 1.5186),
        (-515.076, d5, None),  # 5
        (-1586.105, 2.0, 1.75692),
        (23.033, 3.6, 1.80458),
        (105.851, d8, None),
        (-39.172, 2.0, 1.77279),
        (-112.696, 2.3, 1.80458),  # 10
        (-58.945, d11, None),
        (55.181, 2.5, 1.86074),
        (31.581, 3.0, None),
        (386.036, 4.0, 1.5186),
        (-104.239, 0.5, None),  # 15
        (37.534, 4.8, 1.56384),
        (-33.568, 1.5, 1.6727),
        (-51.35, d18, None),
        (1121.194, 2.5, 1.80458),
        (-39.387, 1.8, 1.80411),  # 20
        (34.827, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508847A/embodiment-4")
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
