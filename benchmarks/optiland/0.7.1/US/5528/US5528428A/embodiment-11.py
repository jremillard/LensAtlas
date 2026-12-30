"""Camera lens, 7 elements, 28.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (INF, 1.65, 20.490914),
    2: (252.3, 1.545, 24.009914),
}


def rows(d5, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (12.5065, 1.5, 1.53172),  # 1
        (8.7834, 3.45, None),
        (12.5521, 3.95, 1.84042),
        (-1626.48, 1.0, 1.64831),
        (12.6942, d5, None),  # 5
        (INF, 2.35, None),
        (45.2763, 2.5, 1.80411),
        (-13.7592, 1.0, 1.6727),
        (56.7133, 1.15, None),
        (-25.5838, 2.95, 1.79668),  # 10
        (-10.3313, 0.8, None),
        (-8.8304, 1.5, 1.58144),
        (-16.1578, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528428A/embodiment-11")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
