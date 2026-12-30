"""Afocal telescope for a thermal imager, 7 times, germanium. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 46.63, None),  # 1
    (-254.02, 8.05, 4.003),
    (-117.35, 30.3, None),
    (54.61, 22.91, 4.003),
    (38.1, 12.92, None),  # 5
    (113.54, 3.5, 2.407),
    (INF, 113.02, None),
    (-42.57, 5.09, 4.003),
    (-49.89, 0.005, None),
    (262.13, 7.39, 2.492),  # 10
    (201.68, 104.36, None),
    (-228.09, 12.0, 4.003),
    (-169.06, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4398786A/telescope")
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
out["f_eyepiece"] = focal_length(build(ROWS[1:7]))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
