"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.17175 at the film. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.5168),  # 1
    (INF, 49.56, None),
    (INF, 6.0, 1.5168),
    (INF, 1.0, None),
    (65.1231, 9.11, 1.58599),  # 5
    (-153.032, 0.9, None),
    (51.9944, 10.43, 1.58599),
    (-67.5236, 4.05, 1.6134),
    (126.886, 0.9, None),
    (29.9767, 8.47, 1.48656),  # 10
    (-161.923, 6.71, 1.68248),
    (17.041, 5.91, None),
    (INF, 5.91, None),
    (-18.9197, 3.0, 1.6134),
    (45.7245, 9.07, 1.58599),  # 15
    (-28.3964, 0.94, None),
    (-78.6332, 4.0, 1.6134),
    (30.3167, 14.88, 1.58599),
    (-62.5651, 0.98, None),
    (71.93, 11.72, 1.58599),  # 20
    (-56.759, 19.04, None),
    (77.1517, 18.55, 1.54739),
    (-26.8715, 16.87, 1.72),
    (82.2018, 5.0, None),
    (INF, 8.0, 1.5168),  # 25
    (INF, 15.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5172275A/table-1")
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
