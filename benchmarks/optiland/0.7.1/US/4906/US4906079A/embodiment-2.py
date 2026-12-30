"""Zoom lens, 9 elements, 9.298 to 26.134 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.507, 14.577, 0.24341),
    2: (8.164, 1.276, 6.245, 0.243119),
    3: (14.352, 0.5, 0.832, 0.243542),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (21.6083, 1.2, 1.84666),  # 1
        (17.3958, 0.9, None),
        (19.7348, 5.9, 1.6968),
        (464.3241, d4, None),
        (30.9991, 0.9, 1.6968),  # 5
        (8.3828, 3.5, None),
        (-15.783, 1.0, 1.6968),
        (35.437, d8, None),
        (23.39, 2.0, 1.84666),
        (-119.7807, d10, None),  # 10
        (INF, 1.5, None),
        (19.0913, 9.6237, 1.834),
        (-21.6849, 0.4, None),
        (-11.8618, 1.0, 1.84666),
        (17.4006, 2.2789, None),  # 15
        (52.7559, 4.0, 1.6968),
        (-13.2555, 0.15, None),
        (33.7589, 2.9, 1.6968),
        (-35.5295, 1.0, None),
        (INF, 12.0, 1.51633),  # 20
        (INF, 0.3, None),
        (INF, 6.0, 1.54771),
        (INF, 2.5, None),
        (INF, 1.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-2")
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
