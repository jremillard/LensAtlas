"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.1374 at the film. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 29.05, 1.5168),  # 1
    (INF, 48.58, None),
    (INF, 4.0, 1.5168),
    (INF, 6.0, None),
    (-37.5865, 5.0, 1.65412),  # 5
    (80.1994, 9.88, 1.50137),
    (-51.1244, 1.0, None),
    (103.021, 8.7, 1.58599),
    (-76.5635, 1.33, None),
    (56.9611, 10.05, 1.58599),  # 10
    (117.738, 1.0, None),
    (47.9976, 7.83, 1.48656),
    (-77.408, 1.43, None),
    (-72.1304, 9.87, 1.55836),
    (28.3067, 2.86, None),  # 15
    (INF, 2.86, None),
    (-28.3067, 9.87, 1.55836),
    (72.1304, 1.43, None),
    (77.408, 7.83, 1.48656),
    (-47.9976, 1.0, None),  # 20
    (-148.567, 5.56, 1.58599),
    (-59.4914, 1.11, None),
    (71.015, 12.71, 1.58599),
    (-111.36, 7.5, None),
    (43.2192, 10.0, 1.50137),  # 25
    (-66.2266, 9.16, 1.65412),
    (31.7598, 6.0, None),
    (INF, 4.0, 1.5168),
    (INF, 44.4, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5172275A/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
