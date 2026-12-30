"""Eyepiece, 7 elements, 20 to 8.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.42  # no value depends on it

POSITIONS = {  # d2, d5, d10, d12
    1: (13.81, 13.62, 24.45, 10.0),
    2: (9.33, 28.29, 14.26, 10.0),
    3: (6.83, 43.85, 1.2, 16.0),
}


def rows(d2, d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 3.89, 1.51633),  # 1
        (-51.82, d2, None),
        (-14.686, 3.63, 1.84666),
        (-9.846, 1.63, 1.51454),
        (22.255, d5, None),  # 5
        (-557.272, 2.07, 1.84666),
        (24.314, 12.82, 1.6968),
        (-24.314, 0.5, None),
        (44.954, 5.5, 1.60311),
        (-78.378, d10, None),  # 10
        (22.663, 3.24, 1.51633),
        (40.549, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735019B2/embodiment-1")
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
