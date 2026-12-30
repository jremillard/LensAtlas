"""Optical disc lens, NA 0.6, 5 lenses with a long working distance. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.9612, 0.415, 1.76583),  # 1
    (24.9438, 0.4743, None),
    (-1.5381, 0.4574, 1.72417),
    (INF, 0.48, None),
    (30.3063, 0.4574, 1.76583),  # 5
    (-3.2943, 0.0282, None),
    (4.8709, 0.4178, 1.86887),
    (-7.1083, 0.0282, None),
    (0.8523, 0.4235, 1.86887),
    (1.7219, 0.39257, None),  # 10
    (INF, 0.3388, 1.51633),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4523817A/embodiment-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["focal_first"] = focal_length(build(ROWS[0:2]))
out["focal_front"] = focal_length(build(ROWS[0:4]))
out["focal_last"] = focal_length(build(ROWS[4:10]))
out["focus_without_disc"] = None  # this program cannot calculate it
print(json.dumps(out))
