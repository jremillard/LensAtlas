"""Scanning copier for flat panels, 1:1, NA 0.12, lenses and a mirror, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 535.241  # of the object

ROWS = [  # radius, thickness, index
    (-2949.42, 95.0, 1.526814),  # 1
    (-588.29, 608.0, None),
    (-4822.14, 70.0, 1.526814),
    (-1471.79, 251.0, None),
    (-744.07, 62.0, 1.599644),  # 5
    (-1173.27, 267.0, None),
    (-2099.11, -267.0, "mirror"),
    (-1173.27, -62.0, 1.599644),
    (-744.07, -251.0, None),
    (-1471.79, -70.0, 1.526814),  # 10
    (-4822.14, -608.0, None),
    (-588.29, -95.0, 1.526814),
    (-2949.42, -535.241, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5673135A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
out["f1"] = focal_length(build(ROWS[0:2]))
out["f2"] = focal_length(build(ROWS[2:4]))
out["f3"] = focal_length(build(ROWS[4:6]))
print(json.dumps(out))
