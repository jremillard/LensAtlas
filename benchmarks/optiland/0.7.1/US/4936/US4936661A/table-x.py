"""Zoom lens, 8 elements, 36.2 to 67.6 mm, f/3.5 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.789, 11.563, 9.592),
    2: (2.21, 10.159, 18.969),
    3: (0.5, 8.861, 31.596),
}


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-28.9185, 1.3, 1.7762),  # 1
        (36.7139, 0.1, None),
        (23.042, 2.3, 1.81264),
        (44.9431, d4, None),
        (34.0079, 3.25, 1.72792),  # 5
        (-32.3636, 0.2, None),
        (17.6823, 4.4, 1.51201),
        (-13.5445, 1.0, 1.81264),
        (413.7703, 2.3721, None),
        (-40.7759, 7.0473, 1.66884),  # 10
        (-19.3292, d11, None),
        (-10.4914, 1.2, 1.79014),
        (-903.7652, 0.2, None),
        (188.3742, 4.6894, 1.81264),
        (-37.1374, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-x")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
