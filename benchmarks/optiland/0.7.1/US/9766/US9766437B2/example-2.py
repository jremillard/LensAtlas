"""Endoscope objective, 7 elements, f/3.52 to 3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.036  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (21.0, 0.3171, 2.56634),
    2: (3.15, 2.3141, 0.56934),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.42, 1.88815),  # 1
        (1.2521, 0.826, None),
        (INF, 0.63, 1.51965),
        (INF, 0.1817, None),
        (-4.1214, 0.428, 1.82017),  # 5
        (1.882, 0.7833, 1.85504),
        (-10.0004, d7, None),
        (1.8257, 0.4916, 1.62409),
        (1.8399, d9, None),
        (INF, 0.1045, None),  # 10
        (5.3546, 1.4025, 1.62409),
        (-1.239, 0.294, 1.93429),
        (-3.1201, 0.0525, None),
        (12.3705, 0.554, 1.62409),
        (-3.2966, 0.6352, None),  # 15
        (INF, 4.095, 1.73234),
        (INF, 0.84, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9766437B2/example-2")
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
