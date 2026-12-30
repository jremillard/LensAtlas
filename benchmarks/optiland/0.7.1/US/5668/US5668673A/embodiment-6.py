"""Catadioptric lithography lens for 193 nm, 5 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 169.405  # of the object

ROWS = [  # radius, thickness, index
    (901.701, 30.575, 1.560194),  # 1
    (-510.578, 65.853, None),
    (220.954, 60.0, 1.560194),
    (318.898, 110.0, None),
    (295.985, 33.35, 1.560194),  # 5
    (109.856, 544.112, None),
    (-644.876, -578.247, "mirror"),
    (125.313, -20.0, 1.560194),
    (-19308.942, -133.068, None),
    (285.898, -40.367, 1.560194),  # 10
    (239.639, -32.56, None),
    (838.75, -48.824, 1.560194),
    (270.0, -413.387, None),
    (690.339, -20.0, 1.560194),
    (1371.252, -85.603, None),  # 15
    (769.864, 85.603, "mirror"),
    (1371.252, 20.0, 1.560194),
    (690.339, 478.013, None),
    (193.08, 19.107, 1.501375),
    (-330.493, 3.128, None),  # 20
    (-237.62, 4.8, 1.560194),
    (-404.696, 0.1, None),
    (84.943, 25.587, 1.501375),
    (-168.592, 0.362, None),
    (-164.717, 13.099, 1.560194),  # 25
    (-296.532, 2.263, None),
    (-201.221, 24.203, 1.501375),
    (-184.897, 0.552, None),
    (-353.513, 16.515, 1.560194),
    (-514.935, 0.691, None),  # 30
    (170.098, 29.846, 1.560194),
    (642.145, 6.065, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-6")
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
