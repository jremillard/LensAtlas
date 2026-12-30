"""Optical disc lens, NA 0.65, 6 lenses with a long working distance. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.82  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.1881, 0.4835, 1.68702),  # 1
    (-2.0298, 0.1203, 1.76349),
    (INF, 0.1491, None),
    (-1.6478, 0.1203, 1.76349),
    (2.1054, 0.3368, 1.49226),  # 5
    (INF, 0.1924, None),
    (3.841, 0.4787, 1.49226),
    (-2.4535, 0.0241, None),
    (3.2305, 0.4089, 1.76061),
    (-5.3187, 0.0241, None),  # 10
    (0.842, 0.433, 1.76061),
    (1.6841, 0.34248, None),
    (INF, 0.3608, 1.49388),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4523817A/embodiment-5")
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
out["focal_first"] = focal_length(build(ROWS[0:3]))
out["focal_front"] = focal_length(build(ROWS[0:6]))
out["focal_last"] = focal_length(build(ROWS[6:12]))
out["focus_without_disc"] = None  # this program cannot calculate it
print(json.dumps(out))
