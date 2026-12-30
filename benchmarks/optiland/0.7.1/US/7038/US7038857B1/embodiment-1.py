"""Zoom projection lens, 11 elements, 21.333 to 27.636 mm, f/2.4 to 2.73. Optiland 0.7.1.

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

POSITIONS = {  # d8, d22
    1: (15.961, 33.0),
    2: (9.094, 35.92),
    3: (3.813, 38.83),
}


def rows(d8, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (81.7, 4.46, 1.58913),  # 1
        (INF, 0.1, None),
        (52.3, 2.55, 1.48749),
        (20.0, 8.38, None),
        (-172.4, 1.6, 1.83481),  # 5
        (26.4, 10.52, None),
        (40.3, 9.6, 1.84666),
        (85.81, d8, None),
        (70.2, 3.78, 1.72916),
        (-70.2, 0.1, None),  # 10
        (36.6, 2.61, 1.83481),
        (158.9, 3.0, None),
        (-43.0, 7.24, 1.8044),
        (15.1, 0.0, None),
        (15.1, 9.5, 1.497),  # 15
        (-106.0, 0.1, None),
        (26.2, 3.44, 1.83481),
        (-44.8, 0.11, None),
        (-139.4, 0.9, 1.68893),
        (18.0, 1.73, None),  # 20
        (67.7, 2.02, 1.804),
        (-67.7, d22, None),
        (INF, 3.0, 1.48749),
        (INF, 0.5, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7038857B1/embodiment-1")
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
