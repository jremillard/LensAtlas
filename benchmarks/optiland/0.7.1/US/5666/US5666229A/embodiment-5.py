"""Zoom lens, 10 elements, 39.116 to 111.489 mm, f/4.3 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d14, d20
    1: (2.0592, 3.7321, 2.3167, 15.0631, 9.683669),
    2: (9.0674, 2.834, 3.2148, 8.0602, 24.89118),
    3: (15.3955, 1.4407, 4.6081, 1.7269, 51.31432),
}


def rows(d4, d8, d10, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (25.0989, 1.52, 1.80518),  # 1
        (17.1367, 0.633, None),
        (16.681, 4.18, 1.5168),
        (-1168.1795, d4, None),
        (-26.4996, 1.267, 1.79688),  # 5
        (12.0983, 0.633, None),
        (13.1901, 2.407, 1.80518),
        (71.0524, d8, None),
        (-132.9741, 1.9, 1.77279),
        (-30.5999, d10, None),  # 10
        (INF, 1.9, None),
        (46.2375, 3.926, 1.5186),
        (-8.9901, 1.52, 1.80518),
        (-14.7818, d14, None),
        (-181.2302, 3.167, 1.80518),  # 15
        (-25.2922, 0.127, None),
        (-41.3488, 1.392, 1.84042),
        (137.0659, 4.813, None),
        (-15.252, 1.52, 1.713),
        (-103.1714, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-5")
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
