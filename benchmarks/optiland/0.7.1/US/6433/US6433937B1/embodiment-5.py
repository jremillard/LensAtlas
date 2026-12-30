"""Endoscope objective, 6 elements, 1 to 1.232 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d2, d7, d12
    1: (8.156, 1.3374, 0.1917, 0.0),
    2: (0.816, 0.7305, 0.7986, 0.0),
}


def rows(d2, d7, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 0.3293, 1.883),  # 1
        (1.1762, d2, None),
        (1.9023, 0.3961, 1.762),
        (-3.652, 0.4473, None),
        (INF, 0.3359, None),  # 5
        (6.2917, 0.7524, 1.755),
        (-1.1695, d7, None),
        (-0.7799, 0.2447, 1.755),
        (-6.3073, 0.4078, 1.883),
        (-1.8595, 0.4078, None),  # 10
        (4.0782, 1.08, 1.757),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433937B1/embodiment-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
