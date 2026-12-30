"""Catadioptric lithography lens, 4 times smaller, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 112.472  # of the object

ROWS = [  # radius, thickness, index
    (977.575, 30.0, 1.5),  # 1
    (-1030.934, 15.0, None),
    (-1446.147, 20.0, 1.5),
    (-1878.184, 0.5, None),
    (316.624, 30.0, 1.5),  # 5
    (289.149, 613.035, None),
    (-407.188, 20.0, 1.5),
    (-469.137, 226.192, None),
    (-692.557, -226.192, "mirror"),
    (-469.137, -20.0, 1.5),  # 10
    (-407.188, -182.064, None),
    (-6117.578, -20.0, 1.5),
    (3775.716, -0.5, None),
    (-136.376, -71.12, 1.5),
    (881.988, -212.075, None),  # 15
    (2473.277, -20.0, 1.5),
    (-44915.848, -371.392, None),
    (608.0, 371.392, "mirror"),
    (-44915.848, 20.0, 1.5),
    (2473.277, 125.565, None),  # 20
    (254.431, 17.0, 1.5),
    (452.4, 0.01, None),
    (94.027, 46.97, 1.5),
    (69.588, 5.0, None),
    (76.436, 51.6, 1.5),  # 25
    (458.225, 11.117, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-2")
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
