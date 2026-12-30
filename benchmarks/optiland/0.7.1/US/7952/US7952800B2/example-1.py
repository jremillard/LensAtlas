"""Zoom relay lens of a microscope, magnification 1.5 to 0.857, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (1.0, 24.29, 14.82, 127.47),
    2: (47.03, 19.16, 1.0, 100.39),
    3: (63.09, 16.63, 7.61, 80.26),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-40.4525, 4.0, 1.7859),  # 1
        (-29.1136, 3.0, 1.80384),
        (-29.9569, d3, None),
        (-43.5707, 3.0, 1.7552),
        (-22.0222, 2.0, 1.76684),  # 5
        (102.9406, d6, None),
        (-601.8816, 5.0, 1.788),
        (-31.7644, 2.0, 1.71736),
        (-67.5321, d9, None),
        (243.9681, 5.0, 1.788),  # 10
        (-43.8524, 2.0, 1.79504),
        (-175.6264, d12, None),
        (INF, 61.8, None),
        (71.445, 5.8, 1.5168),
        (-52.461, 3.0, 1.64769),  # 15
        (-176.758, 115.82, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7952800B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
out["pupil_1"] = None  # this program cannot calculate it
out["pupil_2"] = None  # this program cannot calculate it
out["pupil_3"] = None  # this program cannot calculate it
print(json.dumps(out))
