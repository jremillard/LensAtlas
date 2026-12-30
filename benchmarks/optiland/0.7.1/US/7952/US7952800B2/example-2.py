"""Zoom relay lens of a microscope, magnification 1.5 to 0.857, example 2. Optiland 0.7.1.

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
DISTANCE = 18.06  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (1.93, 24.06, 15.93, 127.59),
    2: (40.83, 18.1, 11.91, 98.67),
    3: (53.14, 14.83, 22.2, 79.34),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-41.10414, 4.0, 1.7859),  # 1
        (-27.57384, 3.0, 1.80384),
        (-29.09286, d3, None),
        (-42.66255, 3.0, 1.7552),
        (-23.02371, 2.0, 1.76684),  # 5
        (96.55612, d6, None),
        (-264.10341, 5.0, 1.788),
        (-29.63222, 2.0, 1.71736),
        (-60.22013, d9, None),
        (-1228.31671, 5.0, 1.788),  # 10
        (-35.7704, 2.0, 1.79504),
        (-94.062, d12, None),
        (INF, 61.8, None),
        (71.445, 5.8, 1.5168),
        (-52.461, 3.0, 1.64769),  # 15
        (-176.758, 115.82, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7952800B2/example-2")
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
