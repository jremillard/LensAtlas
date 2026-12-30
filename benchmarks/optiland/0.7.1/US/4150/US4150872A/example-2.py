"""Wide-angle lens, 11 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (354.16, 18.54, 1.6968),  # 1
    (1036.22, 0.49, None),
    (120.38, 5.83, 1.7725),
    (58.41, 20.73, None),
    (96.61, 5.87, 1.618),  # 5
    (58.64, 11.02, None),
    (99.73, 5.83, 1.618),
    (59.63, 23.64, None),
    (163.63, 44.85, 1.80518),
    (-356.38, 14.56, None),  # 10
    (538.87, 12.86, 1.6968),
    (-132.15, 0.49, None),
    (-428.65, 19.03, 1.80518),
    (142.67, 5.83, None),
    (2709.46, 5.87, 1.80518),  # 15
    (163.98, 16.26, 1.48749),
    (-80.29, 0.49, None),
    (-123.78, 6.6, 1.804),
    (-123.65, 0.49, None),
    (-22163.88, 9.71, 1.79952),  # 20
    (-227.99, 178.499631, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4150872A/example-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
