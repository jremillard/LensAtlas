"""Measuring lens, telecentric on both sides, 0.2x, version 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 151.702  # of the object

ROWS = [  # radius, thickness, index
    (125.36, 13.0, 1.48749),  # 1
    (-67.71, 4.5, 1.62004),
    (-187.0, 120.0, None),
    (56.56, 10.0, 1.57099),
    (-82.5, 6.0, None),  # 5
    (-58.278, 3.8, 1.57501),
    (66.7, 36.278, None),
    (-40.0, 1.1, 1.6485),
    (14.003, 3.5, None),
    (31.65, 2.0, 1.58144),  # 10
    (15.994, 7.3, 1.72916),
    (-26.978, 14.2, None),
    (58.74, 2.0, 1.60342),
    (12.496, 8.2, 1.48749),
    (-25.654, 35.445, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6639653B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f_front"] = focal_length(build(ROWS[0:7]))
out["f_rear"] = focal_length(build(ROWS[7:15]))
print(json.dumps(out))
