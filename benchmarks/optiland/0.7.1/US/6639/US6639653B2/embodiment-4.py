"""Measuring lens, telecentric on both sides, 0.2x, version 4. Optiland 0.7.1.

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
DISTANCE = 161.051  # of the object

ROWS = [  # radius, thickness, index
    (96.68, 3.0, 1.8061),  # 1
    (51.315, 12.0, 1.62041),
    (-700.0, 120.0, None),
    (88.766, 6.0, 1.7433),
    (-33.937, 2.0, 1.59551),  # 5
    (-134.849, 5.0, None),
    (-54.0, 3.0, 1.60738),
    (81.51, 32.583, None),
    (-12.159, 1.2, 1.54072),
    (10.16, 5.0, 1.741),  # 10
    (-14.72, 5.0, None),
    (-7.8, 3.0, 1.51823),
    (-14.259, 11.0, None),
    (44.09, 2.0, 1.7495),
    (12.398, 6.5, 1.64),  # 15
    (-27.837, 26.213, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6639653B2/embodiment-4")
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
