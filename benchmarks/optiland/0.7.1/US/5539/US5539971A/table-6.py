"""Relay module of a disposable endoscope, all plastic, no rods, 1:1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 12.433  # of the object

ROWS = [  # radius, thickness, index
    (-2206.0, 1.0, 1.590081),  # 1
    (-24.2712, 29.537, None),
    (31.9766, 1.0, 1.493795),
    (-13.8659, 0.127, None),
    (-13.7739, 1.0, 1.59501),  # 5
    (-47.7703, 16.732, None),
    (47.7703, 1.0, 1.59501),
    (13.7739, 0.127, None),
    (13.8659, 1.0, 1.493795),
    (-31.9766, 29.537, None),  # 10
    (24.2712, 1.0, 1.590081),
    (2206.0, 12.433, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539971A/table-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
