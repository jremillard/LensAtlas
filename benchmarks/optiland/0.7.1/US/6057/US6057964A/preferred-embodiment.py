"""Zoom lens for a laser projector, 15 elements, angles times 0.57 to 1.52. Optiland 0.7.1.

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

POSITIONS = {  # d13, d19
    1: (96.7, 5.9),
    2: (65.4, 10.2),
    3: (43.0, 15.6),
    4: (24.8, 23.4),
    5: (12.2, 33.0),
}


def rows(d13, d19):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (101.0, 4.0, 1.7343),  # 1
        (35.0, 10.0, 1.6225),
        (-94.0, 0.5, None),
        (44.0, 6.0, 1.6225),
        (112.0, 0.5, None),  # 5
        (24.0, 10.0, 1.6225),
        (55.0, 3.0, 1.5343),
        (14.0, 22.0, None),
        (INF, 42.0, None),
        (44.0, 5.0, 1.5421),  # 10
        (-88.0, 15.0, None),
        (62.0, 2.0, 1.5848),
        (24.0, d13, None),
        (54.0, 10.0, 1.5187),
        (-20.0, 2.0, 1.7923),  # 15
        (-55.0, 8.0, None),
        (87.0, 2.0, 1.5848),
        (16.0, 10.0, 1.5544),
        (-40.0, d19, None),
        (-280.0, 8.0, 1.7617),  # 20
        (-28.0, 2.0, 1.5187),
        (18.0, 15.0, None),
        (-17.0, 3.0, 1.7923),
        (-37.0, 0.5, None),
        (137.0, 5.0, 1.6539),  # 25
        (-80.0, 0.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6057964A/preferred-embodiment")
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
out["f_first"] = focal_length(build(table[0:8]))
out["f_second_1"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[2])
out["f_second_2"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[3])
out["f_second_3"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[4])
out["f_second_4"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[5])
out["f_second_5"] = focal_length(build(table[9:26]))
print(json.dumps(out))
