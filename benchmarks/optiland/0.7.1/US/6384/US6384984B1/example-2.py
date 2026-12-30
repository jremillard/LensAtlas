"""Telescope with a zoom eyepiece, 20 to 61 times. Optiland 0.7.1.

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

POSITIONS = {  # d10, d13, d18, d20
    1: (50.125, 26.209, 41.731, 15.3),
    2: (44.107, 56.344, 17.614, 15.1),
    3: (42.058, 75.002, 1.0, 20.8),
}


def rows(d10, d13, d18, d20):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (178.4, 16.7, 1.497),  # 1
        (-198.4, 2.4, None),
        (-198.4, 6.0, 1.67003),
        (-1583.3, 218.8, None),
        (-171.7, 2.6, 1.5168),  # 5
        (-243.9, 78.0, None),
        (INF, 47.6, 1.5168),
        (INF, 7.0, None),
        (INF, 53.6, 1.5168),
        (INF, d10, None),  # 10
        (-18.907, 6.0, 1.84666),
        (-13.467, 2.5, 1.58913),
        (55.762, d13, None),
        (261.87, 6.2, 1.6968),
        (-55.048, 0.3, None),  # 15
        (50.165, 13.7, 1.58913),
        (-32.5, 2.3, 1.84666),
        (-73.562, d18, None),
        (21.988, 5.0, 1.62041),
        (33.299, d20, None),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6384984B1/example-2")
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


out = {}
table = rows(*POSITIONS[1])
out["objective_f"] = focal_length(build(table[0:6]))
out["eyepiece_f_1"] = focal_length(build(table[10:20]))
table = rows(*POSITIONS[2])
out["eyepiece_f_2"] = focal_length(build(table[10:20]))
table = rows(*POSITIONS[3])
out["eyepiece_f_3"] = focal_length(build(table[10:20]))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
