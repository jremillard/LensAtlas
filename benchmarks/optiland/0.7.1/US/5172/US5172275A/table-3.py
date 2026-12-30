"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.14935 at the film. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 29.05, 1.5168),  # 1
    (INF, 45.92, None),
    (INF, 4.0, 1.5168),
    (INF, 6.0, None),
    (-42.221, 9.93, 1.788),  # 5
    (59.9993, 11.11, 1.58599),
    (-58.3798, 0.5, None),
    (62.1033, 10.2, 1.58599),
    (-79.8413, 0.53, None),
    (73.2211, 5.4, 1.58599),  # 10
    (141.494, 0.5, None),
    (31.2365, 9.98, 1.48656),
    (-137.29, 6.33, 1.734),
    (25.2015, 5.16, None),
    (INF, 5.16, None),  # 15
    (-25.2015, 6.33, 1.734),
    (137.29, 9.98, 1.48656),
    (-31.2365, 0.5, None),
    (-1117.0, 5.73, 1.58599),
    (-92.1109, 0.5, None),  # 20
    (58.8936, 9.64, 1.58599),
    (-79.8413, 4.85, None),
    (50.6343, 10.71, 1.58599),
    (-48.0574, 15.0, 1.788),
    (32.2625, 6.0, None),  # 25
    (INF, 4.0, 1.5168),
    (INF, 46.98, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5172275A/table-3")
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
