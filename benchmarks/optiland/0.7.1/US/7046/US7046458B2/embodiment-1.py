"""Fisheye lens, 11 elements, 1 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (28.772, 1.4, 1.80153),  # 1
    (10.153, 4.05, None),
    (27.858, 1.12, 1.7448),
    (7.496, 4.67, None),
    (-784.15, 0.98, 1.7244),  # 5
    (8.983, 3.21, None),
    (13.228, 1.95, 1.8325),
    (-22.319, 0.09, None),
    (43.491, 0.79, 1.65715),
    (6.516, 10.1, None),  # 10
    (11.664, 0.59, 1.7896),
    (4.526, 0.4, None),
    (10.488, 1.29, 1.76798),
    (INF, 1.07, None),
    (INF, 2.54, None),  # 15
    (8.37, 2.01, 1.48944),
    (-8.165, 0.09, None),
    (-589.324, 0.59, 1.89999),
    (6.659, 0.41, None),
    (13.773, 2.35, 1.52858),  # 20
    (-9.534, 0.08, None),
    (7.585, 2.12, 1.61993),
    (-29.097, 0.0, None),
    (INF, 1.75, 1.5168),
    (INF, 5.630423, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046458B2/embodiment-1")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
print(json.dumps(out))
