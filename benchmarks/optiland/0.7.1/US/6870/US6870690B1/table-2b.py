"""Zoom lens inside an infrared zoom lens, 15.6 to 45.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.78  # no value depends on it

POSITIONS = {  # object distance, d3, d4, d7
    1: (INF, 1.0, 1.893, 17.95646),
    2: (INF, 1.0, 12.15629, 11.89784),
    3: (INF, 1.0, 17.84855, 2.0),
    4: (600.0, 4.59219, 17.84855, 2.0),
}


def rows(d3, d4, d7):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (24.222, 1.0, 1.62004),  # 1
        (12.50572, 5.0, 1.5168),
        (-100.61852, d3, None),
        (INF, d4, None),
        (-18.59648, 1.4, 1.80518),  # 5
        (-8.66393, 1.0, 1.6779),
        (16.85901, d7, None),
        (24.98206, 1.0, 1.744),
        (8.65542, 4.0, 1.61272),
        (-69.8486, 4.95054, None),  # 10
        (INF, 0.0, None),
        (42.76042, 2.0, 1.84666),
        (14.96671, 1.24397, None),
        (18.30312, 4.0, 1.6779),
        (-17.88973, 4.0, None),  # 15
        (INF, 21.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6870690B1/table-2b")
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
lens = build(table)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
