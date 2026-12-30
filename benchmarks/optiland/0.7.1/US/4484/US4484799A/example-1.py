"""Wide-angle zoom lens, 9 elements, 1 to 1.5045 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.945759, 1.399503),
    2: (0.174965, 1.714),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (1.658892, 0.047288, 1.72342),  # 1
        (0.804543, 0.113491, None),
        (1.27531, 0.047288, 1.80518),
        (0.786038, 0.179694, None),
        (23.849087, 0.041557, 1.72342),  # 5
        (1.21814, 0.006756, None),
        (0.923918, 0.160779, 1.80518),
        (22.190507, d8, None),
        (1.991961, 0.05911, 1.6935),
        (-7.437378, 0.008181, None),  # 10
        (0.686304, 0.075661, 1.744),
        (2.085653, 0.149156, None),
        (-1.560376, 0.141864, 1.80518),
        (0.845674, 0.056746, None),
        (-2.832972, 0.075661, 1.744),  # 15
        (-0.733727, 0.006755, None),
        (-8.332682, 0.056746, 1.6779),
        (-1.867355, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4484799A/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
