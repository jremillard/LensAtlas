"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 160.328  # of the object

ROWS = [  # radius, thickness, index
    (226.29, 20.0, 1.46799),  # 1
    (112.74, 12.0, None),
    (186.919, 28.0, 1.50855),
    (-267.368, 48.845, None),
    (203.766, 30.0, 1.50855),  # 5
    (-153.468, 2.0, None),
    (-235.2, 15.0, 1.46799),
    (105.304, 45.805, None),
    (-154.442, 18.0, 1.46799),
    (661.852, 128.795, None),  # 10
    (INF, -85.5, "mirror"),
    (156.613, -24.0, 1.50855),
    (303.843, -34.0, None),
    (425.644, 34.0, "mirror"),
    (303.843, 24.0, 1.50855),  # 15
    (156.613, 85.5, None),
    (INF, 20.0, 1.50855),
    (INF, 60.0, None),
    (296.017, 20.0, 1.46799),
    (-3775.726, 8.5, None),  # 20
    (132.037, 20.0, 1.46799),
    (386.661, 80.662, None),
    (90.751, 16.727, 1.46799),
    (1020.086, 4.6, None),
    (-378.373, 11.0, 1.50855),  # 25
    (51.955, 0.4, None),
    (51.881, 19.0, 1.46799),
    (-402.49, 0.2, None),
    (66.487, 11.242, 1.46799),
    (383.884, 1.0, None),  # 30
    (580.0, 10.0, 1.50855),
    (39.378, 1.6, None),
    (43.274, 13.0, 1.46799),
    (514.049, 14.381, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289312A/table-1")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
