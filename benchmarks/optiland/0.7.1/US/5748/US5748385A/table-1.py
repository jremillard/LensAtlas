"""Endoscope objective with two field angles, switched by a relay lens. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.041  # no value depends on it

POSITIONS = {  # object distance, d12, d18
    1: (10.0, 4.0, 3.4),
    2: (10.0, 3.4, 4.0),
    3: (20.11, 4.4, 3.1),
    4: (5.37, 3.4, 4.1),
}


def rows(d12, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.4, 1.8155),  # 1
        (0.7018, 0.25, None),
        (11.5555, 0.95, 1.72342),
        (INF, 0.05, None),
        (INF, 0.05, None),  # 5
        (-6.1735, 1.0, 1.72),
        (-1.1219, 0.1, None),
        (4.1339, 1.3, 1.72),
        (-0.953, 0.4, 1.78472),
        (-5.7925, 1.8, None),  # 10
        (4.4328, 0.5, 1.62041),
        (-3.1553, d12, None),
        (1.8283, 0.5, 1.62041),
        (-0.9837, 0.2, 1.7995),
        (-8.6943, 0.4, None),  # 15
        (8.6943, 0.2, 1.7995),
        (0.9837, 0.5, 1.62041),
        (-1.8283, d18, None),
        (-2.2654, 0.5, 1.62004),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5748385A/table-1")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
