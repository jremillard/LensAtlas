"""Zoom lens, 13 elements, 38.789 to 134.303 mm, f/4.1 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d13, d17, d22
    1: (2.2273, 10.8513, 3.7674, 7.5349, 15.11744),
    2: (8.041, 4.6265, 6.5729, 4.7295, 33.50728),
    3: (14.2816, 1.2558, 8.7907, 2.5116, 59.85549),
}


def rows(d3, d8, d13, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (87.6549, 1.38, 1.86074),  # 1
        (39.2015, 4.4, 1.5186),
        (-62.7175, d3, None),
        (-45.903, 1.26, 1.713),
        (19.5941, 3.27, 1.80458),  # 5
        (178.9901, 1.51, None),
        (-22.5805, 1.26, 1.79668),
        (-73.6686, d8, None),
        (79.3709, 1.88, 1.58913),
        (-67.2061, 0.13, None),  # 10
        (20.4984, 2.51, 1.58913),
        (-49.3638, 1.26, 1.80384),
        (-153.4973, d13, None),
        (INF, 1.88, None),
        (34.0595, 2.51, 1.51835),  # 15
        (-18.5751, 1.26, 1.80518),
        (-76.0016, d17, None),
        (-67.5899, 2.89, 1.80518),
        (-16.301, 1.26, 1.84042),
        (-92.0923, 4.63, None),  # 20
        (-11.0898, 1.51, 1.77279),
        (-22.1015, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-31")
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
