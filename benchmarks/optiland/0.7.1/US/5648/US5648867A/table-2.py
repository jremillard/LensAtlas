"""Lens for photo printers that turns the picture, 57 mm, F/8. Optiland 0.7.1.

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
DISTANCE = 484.3  # of the object

ROWS = [  # radius, thickness, index
    (80.08, 7.0, 1.694),  # 1
    (-116.55, 3.1, 1.5421),
    (29.314, 6.7, None),
    (INF, 2.7, 1.5749),
    (59.47, 13.3, None),  # 5
    (1112.0, 2.2, 1.5749),
    (40.0, 5.5, 1.6167),
    (-112.14, 11.0, None),
    (INF, 44.0, 1.7343),
    (INF, 0.0, None),  # 10
    (INF, 44.0, 1.7343),
    (INF, 11.0, None),
    (84.58, 5.5, 1.4879),
    (-59.47, 2.7, 1.6167),
    (88.76, 2.5, None),  # 15
    (-264.0, 4.5, 1.5749),
    (-59.47, 0.5, None),
    (112.89, 5.5, 1.4879),
    (-112.89, 4.0, None),
    (INF, 78.65, 1.6241),  # 20
    (INF, 64.7, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5648867A/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
