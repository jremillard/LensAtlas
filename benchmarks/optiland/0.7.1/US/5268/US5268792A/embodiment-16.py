"""Compact zoom lens for 35 mm film, f = 36.2 to 53 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d12
    1: (7.32, 1.908, 13.758, 5.613),
    2: (0.945, 1.908, 12.554, 16.458),
    3: (3.857, 1.908, 12.947, 10.94),
}


def rows(d2, d4, d8, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-35.148, 1.3, 1.57086),  # 1
        (61.193, d2, None),
        (75.049, 3.6, 1.60718),
        (-31.097, d4, None),
        (11.907, 4.0, 1.57086),  # 5
        (-32.563, 1.0, 1.74707),
        (32.563, 2.402, None),
        (INF, d8, None),
        (-7.833, 1.2, 1.6998),
        (-13.43, 0.2, None),  # 10
        (1405.963, 3.8, 1.7231),
        (-52.074, d12, None),
        (INF, 6.895, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-16")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
