"""Endoscope objective, 7 elements, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.033  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (19.8, 0.29898, 2.40541),
    2: (2.97, 2.16902, 0.53537),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.396, 1.88815),  # 1
        (1.1938, 0.7619, None),
        (INF, 0.594, 1.51965),
        (INF, 0.1746, None),
        (-3.8364, 0.4006, 1.82017),  # 5
        (1.7474, 0.8067, 1.85504),
        (-11.0669, d7, None),
        (1.76, 0.451, 1.62409),
        (1.7806, d9, None),
        (INF, 0.0515, None),  # 10
        (4.2331, 1.3358, 1.57124),
        (-1.1682, 0.2772, 2.01169),
        (-2.2989, 0.0495, None),
        (10.8754, 0.5384, 1.51825),
        (-2.9156, 0.5989, None),  # 15
        (INF, 3.861, 1.73234),
        (INF, 0.792, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9766437B2/example-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
