"""Zoom lens, 18 elements, 36.1 to 194 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d32
    1: (2.46, 18.37, 18.28, 48.53),
    2: (21.87, 8.7, 8.54, 73.5),
    3: (36.95, -0.01, 2.17, 89.79),
}


def rows(d5, d13, d19, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (268.4, 1.3, 1.805),  # 1
        (69.1, 7.5, 1.498),
        (-122.2, 0.1, None),
        (49.8, 3.6, 1.84),
        (122.4, d5, None),  # 5
        (101.9, 0.9, 1.903),
        (24.4, 3.4, None),
        (153.4, 4.4, 1.861),
        (-21.9, 0.9, 1.877),
        (88.3, 3.1, None),  # 10
        (-25.5, 0.9, 1.744),
        (38.5, 3.7, 1.861),
        (-591.6, d13, None),
        (-4145.0, 3.8, 1.498),
        (-40.1, 0.1, None),  # 15
        (36.3, 4.1, 1.498),
        (-114.4, 1.5, None),
        (-44.1, 1.0, 1.861),
        (-80.9, d19, None),
        (INF, 0.8, None),  # 20
        (119.0, 1.3, 1.767),
        (37.3, 4.2, 1.517),
        (-79.6, 0.1, None),
        (36.9, 4.5, 1.62),
        (INF, 7.0, None),  # 25
        (-96.8, 1.0, 1.773),
        (34.9, 4.2, None),
        (-179.9, 3.4, 1.518),
        (-41.3, 0.1, None),
        (66.8, 8.0, 1.518),  # 30
        (-34.5, 1.0, 1.797),
        (-103.5, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4632519A/table-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
