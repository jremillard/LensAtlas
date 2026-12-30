"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.14935 at the film. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 29.05, 1.5168),  # 1
    (INF, 32.83, None),
    (INF, 4.0, 1.5168),
    (INF, 6.0, None),
    (-60.5627, 15.0, 1.88067),  # 5
    (115.8846, 1.0, None),
    (107.9397, 10.96, 1.58599),
    (-65.7726, 1.0, None),
    (138.931, 12.32, 1.58599),
    (-138.931, 1.0, None),  # 10
    (73.2334, 6.92, 1.58599),
    (311.9358, 5.55, None),
    (35.4585, 10.09, 1.48656),
    (-94.9292, 1.01, None),
    (-90.9826, 5.62, 1.55836),  # 15
    (26.5409, 4.61, None),
    (INF, 4.4, None),
    (-28.514, 7.96, 1.55836),
    (82.3597, 1.5, None),
    (90.7535, 10.05, 1.48656),  # 20
    (-38.2278, 5.06, None),
    (875.9562, 7.18, 1.58599),
    (-87.3401, 1.0, None),
    (74.7287, 8.07, 1.58599),
    (-268.6047, 1.0, None),  # 25
    (41.0706, 9.59, 1.58599),
    (-203.6064, 1.0, None),
    (-256.9018, 11.36, 1.88067),
    (29.0914, 6.0, None),
    (INF, 4.0, 1.5168),  # 30
    (INF, 44.884, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5172275A/table-4")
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
