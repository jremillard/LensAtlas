"""Zoom projection lens for liquid crystal projectors, 52.12 mm setting, f/3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 4300.0  # of the object

ROWS = [  # radius, thickness, index
    (206.63, 5.29, 1.806),  # 1
    (-477.02, 0.2, None),
    (158.5, 3.0, 1.806),
    (36.81, 13.76, None),
    (35.05, 3.72, 1.805),  # 5
    (39.85, 15.04, None),
    (-51.25, 2.0, 1.52614),
    (1039.11, 3.68, 1.806),
    (-121.22, 44.83, None),
    (62.97, 4.03, 1.76443),  # 10
    (-258.44, 32.68, None),
    (-38.0, 9.0, 1.79632),
    (161.69, 11.0, 1.54751),
    (-69.17, 8.53, None),
    (-3875.38, 2.2, 1.76397),  # 15
    (106.44, 3.39, None),
    (3857.59, 6.33, 1.713),
    (-80.56, 0.2, None),
    (86.44, 8.53, 1.78848),
    (-238.24, 2.34, None),  # 20
    (INF, 45.0, 1.5168),
    (INF, 10.0, None),
    (INF, 35.0, 1.71736),
    (INF, 8.0, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417972B1/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
print(json.dumps(out))
