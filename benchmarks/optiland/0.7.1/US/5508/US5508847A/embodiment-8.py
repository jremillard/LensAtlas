"""Zoom lens, 13 elements, 76.5 to 292 mm, f/4.32 to 5.56. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d13, d19, d23
    1: (2.7195, 2.9937, 50.8448, 24.7594, 42.377726),
    2: (25.5358, 13.2937, 22.0377, 17.8495, 67.794265),
    3: (58.8423, 10.4787, 2.3511, 1.8495, 105.814438),
}


def rows(d5, d9, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (505.495, 1.8, 1.80454),  # 1
        (84.945, 7.2, 1.49782),
        (-260.522, 0.4, None),
        (84.39, 5.9, 1.603),
        (-2033.468, d5, None),  # 5
        (-117.357, 1.7, 1.77279),
        (47.537, 2.0, None),
        (36.074, 4.6, 1.60342),
        (1195.267, d9, None),
        (-71.597, 1.5, 1.84042),  # 10
        (44.275, 1.0, None),
        (51.89, 4.2, 1.75692),
        (-123.012, d13, None),
        (82.496, 1.5, 1.62004),
        (48.373, 5.4, 1.5186),  # 15
        (-62.147, 0.2, None),
        (56.255, 5.8, 1.603),
        (-40.874, 1.4, 1.80384),
        (-386.775, d19, None),
        (2638.718, 2.3, 1.86074),  # 20
        (-89.45, 3.8, None),
        (-84.533, 1.5, 1.77279),
        (35.104, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508847A/embodiment-8")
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
