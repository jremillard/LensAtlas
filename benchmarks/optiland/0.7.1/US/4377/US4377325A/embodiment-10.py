"""Zoom lens, 10 elements, 102.57 to 193 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (5.641, 37.314, 6.823, 110.238524),
    2: (26.716, 16.24, 27.897, 110.005597),
    3: (41.851, 1.104, 43.032, 110.023461),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (105.943, 8.16, 1.641),  # 1
        (-88.174, 2.56, 1.6398),
        (413.942, d3, None),
        (592.383, 1.58, 1.47069),
        (52.878, 5.28, None),  # 5
        (-50.695, 1.49, 1.56384),
        (58.485, 6.39, 1.64769),
        (-162.423, d8, None),
        (98.044, 1.51, 1.78472),
        (41.174, 8.01, 1.6393),  # 10
        (-90.784, d11, None),
        (52.793, 3.95, 1.617),
        (495.894, 6.01, None),
        (-79.838, 2.16, 1.5814),
        (61.776, 7.38, None),  # 15
        (-93.198, 5.59, 1.6516),
        (-47.068, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-10")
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
