"""Measuring lens, telecentric on both sides, 0.2x, version 3. Optiland 0.7.1.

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
DISTANCE = 159.623  # of the object

ROWS = [  # radius, thickness, index
    (95.262, 3.0, 1.8061),  # 1
    (51.5, 12.0, 1.62041),
    (-840.0, 120.0, None),
    (87.985, 6.0, 1.7433),
    (-34.9, 2.0, 1.59551),  # 5
    (-137.0, 5.0, None),
    (-52.483, 3.0, 1.60738),
    (88.0, 33.257, None),
    (-27.856, 1.2, 1.51742),
    (14.66, 4.1, None),  # 10
    (35.285, 1.5, 1.59551),
    (15.64, 6.3, 1.7433),
    (-32.822, 13.0, None),
    (41.019, 2.5, 1.6727),
    (12.67, 8.6, 1.5168),  # 15
    (-30.5, 33.175, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6639653B2/embodiment-3")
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
