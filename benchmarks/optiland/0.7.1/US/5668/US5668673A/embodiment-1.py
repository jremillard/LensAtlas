"""Catadioptric lithography lens, 4 times smaller, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 47.063  # of the object

ROWS = [  # radius, thickness, index
    (677.873, 25.0, 1.5),  # 1
    (-988.28, 22.657, None),
    (591.515, 25.02, 1.5),
    (288.196, 990.0, None),
    (-744.372, -479.502, "mirror"),  # 5
    (-131.046, -12.701, 1.5),
    (-83.678, -3.0, None),
    (-88.873, -53.909, 1.5),
    (742.557, -250.755, None),
    (2588.139, -20.0, 1.5),  # 10
    (24840.89, -376.15, None),
    (681.247, 376.15, "mirror"),
    (24840.89, 20.0, 1.5),
    (2588.139, 203.875, None),
    (277.553, 16.5, 1.5),  # 15
    (621.605, 0.05, None),
    (103.075, 61.334, 1.5),
    (74.101, 5.0, None),
    (81.631, 54.747, 1.5),
    (461.143, 9.946, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
