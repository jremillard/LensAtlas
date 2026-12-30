"""Projection lens, four elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 884.0  # of the object

ROWS = [  # radius, thickness, index
    (25.14608, 12.8, 1.651597),  # 1
    (34.77398, 14.76302, None),
    (INF, 9.944934, None),
    (-13.71061, 9.668122, 1.784696),
    (-22.50503, 1.3, None),  # 5
    (INF, 9.698434, 1.62041),
    (-43.81694, 49.42549, None),
    (92.80003, 12.8, 1.743972),
    (INF, 4.6, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626764B2/embodiment-3")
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
out["image"] = focus(lens)
radius, thickness, index = ROWS[7]
out["f4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
print(json.dumps(out))
