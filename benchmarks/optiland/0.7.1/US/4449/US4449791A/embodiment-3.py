"""Copying zoom lens, 16 elements, 32.214 to 93.791 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d17, d29
    1: (341.18042, 1.548, 37.525, 47.61974),
    2: (334.13417, 12.233, 26.84, 53.25672),
    3: (324.48109, 24.216, 14.856, 63.52546),
    4: (304.7891, 35.201, 3.872, 82.31958),
}


def rows(d7, d17, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (131.806, 2.0, 1.71736),  # 1
        (56.247, 11.0, 1.67025),
        (-208.885, 1.0, None),
        (-149.871, 2.0, 1.54814),
        (434.555, 0.1, None),  # 5
        (48.661, 4.0, 1.717),
        (82.614, d7, None),
        (27.655, 0.9, 1.55115),
        (14.51, 3.7, None),
        (62.59, 0.9, 1.55115),  # 10
        (22.908, 3.2, None),
        (-51.007, 2.0, 1.71736),
        (-26.403, 1.4, None),
        (-24.72, 0.9, 1.6223),
        (296.098, 0.1, None),  # 15
        (26.79, 2.0, 1.71736),
        (61.177, d17, None),
        (40.653, 3.0, 1.62041),
        (-34.546, 0.9, 1.80518),
        (-64.772, 0.1, None),  # 20
        (17.153, 1.7, 1.60311),
        (38.274, 4.2, None),
        (-172.19, 1.9, 1.78797),
        (18.932, 2.2, None),
        (-68.879, 0.9, 1.61266),  # 25
        (30.859, 3.1, 1.51823),
        (-21.455, 0.1, None),
        (30.206, 2.1, 1.5186),
        (180.423, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4449791A/embodiment-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
out["fg1"] = focal_length(build(table[0:7]))
out["fg2"] = focal_length(build(table[7:17]))
out["fg3"] = focal_length(build(table[17:29]))
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
