"""Zoom lens, 10 elements, 52.9 to 80.1 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16, d19
    1: (36.533, 27.9013, 37.0),
    2: (22.0641, 9.3444, 70.0),
    3: (6.8608, 8.474, 86.1),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (81.912, 10.2, 1.59507),  # 1
        (-398.128, 0.9, None),
        (231.32, 1.9, 1.6779),
        (47.0, 8.5, None),
        (-250.27, 1.9, 1.713),  # 5
        (34.11, 6.9, None),
        (41.2, 4.9, 1.56965),
        (552.564, d8, None),
        (47.04, 2.8, 1.6583),
        (-173.84, 0.1, None),  # 10
        (24.2, 3.79, 1.6968),
        (45.77, 4.89, None),
        (-146.51, 1.9, 1.80518),
        (23.2, 5.3, None),
        (141.79, 9.6, 1.62588),  # 15
        (-33.244, d16, None),
        (-70.0, 1.5, 1.62041),
        (-768.8, 3.0, 1.6223),
        (-98.862, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4303311A/embodiment-2")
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
