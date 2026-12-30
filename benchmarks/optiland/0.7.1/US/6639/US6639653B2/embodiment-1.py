"""Measuring lens, telecentric on both sides, 0.2x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 150.021  # of the object

ROWS = [  # radius, thickness, index
    (124.891, 12.0, 1.48749),  # 1
    (-68.541, 3.0, 1.62004),
    (-192.006, 120.0, None),
    (62.481, 7.0, 1.6968),
    (-81.461, 3.0, 1.64769),  # 5
    (-112.691, 5.9, None),
    (-72.237, 2.5, 1.65844),
    (66.46, 39.604, None),
    (-28.104, 1.3, 1.51742),
    (14.468, 4.1, None),  # 10
    (35.034, 1.5, 1.59551),
    (15.477, 6.3, 1.7432),
    (-32.728, 13.0, None),
    (41.016, 2.4, 1.6727),
    (12.68, 8.6, 1.51633),  # 15
    (-30.622, 33.17, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6639653B2/embodiment-1")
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
out["f_front"] = focal_length(build(ROWS[0:8]))
out["f_rear"] = focal_length(build(ROWS[8:16]))
print(json.dumps(out))
