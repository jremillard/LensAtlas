"""Zoom lens, 8 elements, 100 to 190.3 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (84.69, 121.7459),
    2: (26.12, 155.5874),
    3: (1.32, 182.8535),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (101.799, 5.0, 1.65844),  # 1
        (58.7639, 20.95, None),
        (-2567.561, 3.61, 1.65844),
        (109.0964, 12.06, None),
        (90.9147, 9.36, 1.7552),  # 5
        (185.0424, d6, None),
        (107.2556, 8.17, 1.60311),
        (-1095.825, 0.42, None),
        (66.0308, 8.51, 1.60311),
        (180.8917, 6.67, None),  # 10
        (83.1661, 12.61, 1.60311),
        (139.4522, 2.68, None),
        (-463.8195, 5.12, 1.80518),
        (50.2922, 13.26, None),
        (219.199, 8.83, 1.63636),  # 15
        (-100.9856, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4299452A/embodiment-1")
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
