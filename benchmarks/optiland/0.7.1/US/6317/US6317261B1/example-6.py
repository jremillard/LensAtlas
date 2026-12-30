"""Microscope objective for phase contrast 10x/0.45, 20 mm, with its tube lens. Optiland 0.7.1.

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
DISTANCE = 0.17  # of the object
OBJECT_INDEX = 1.5222

ROWS = [  # radius, thickness, index
    (INF, 4.2, None),  # 1
    (-10.059, 13.29, 1.8041),
    (-13.053, 0.3, None),
    (23.466, 4.5, 1.4978),
    (-19.9, 0.2, None),  # 5
    (15.451, 4.27, 1.4339),
    (-16.087, 7.25, 1.6727),
    (11.863, 4.7, None),
    (-7.017, 1.65, 1.6127),
    (94.422, 7.0, 1.5932),  # 10
    (-12.305, 0.2, None),
    (209.577, 4.2, 1.7408),
    (-24.512, 0.5, None),
    (-49.165, 2.0, 1.744),
    (22.005, 5.0, 1.4978),  # 15
    (-50.715, 100.0, None),
    (75.043, 5.1, 1.6228),
    (-75.043, 2.0, 1.7495),
    (1600.58, 7.5, None),
    (50.256, 5.1, 1.6676),  # 20
    (-84.541, 1.8, 1.6127),
    (36.911, 10.0, None),
    (INF, 30.0, 1.5688),
    (INF, 139.31, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6317261B1/example-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["fo"] = focal_length(build(ROWS[1:16]))
out["ft"] = focal_length(build(ROWS[16:24]))
out["bft"] = None  # this program cannot calculate it
print(json.dumps(out))
