"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 206.194  # of the object

ROWS = [  # radius, thickness, index
    (-730.441, 30.0, 1.56019),  # 1
    (-302.928, 4.657, None),
    (265.869, 40.0, 1.56019),
    (305.215, 373.987, None),
    (INF, 190.0, 1.56019),  # 5
    (INF, 35.128, None),
    (-194.144, 20.0, 1.56019),
    (-1440.408, 94.762, None),
    (-387.896, -94.762, "mirror"),
    (-1440.408, -20.0, 1.56019),  # 10
    (-194.144, -35.128, None),
    (INF, -190.0, 1.56019),
    (INF, -236.433, None),
    (-607.213, -35.0, 1.50138),
    (430.362, -5.0, None),  # 15
    (670.375, -20.0, 1.56019),
    (888.244, -44.811, None),
    (-299.512, -15.0, 1.56019),
    (-214.161, -148.534, None),
    (-485.84, -20.0, 1.56019),  # 20
    (-207.182, -5.0, None),
    (-209.67, -35.0, 1.50138),
    (551.618, -491.952, None),
    (4130.37, -45.6, 1.56019),
    (362.364, -12.0, None),  # 25
    (248.616, -17.1, 1.56019),
    (662.143, -0.57, None),
    (-706.743, -30.0, 1.56019),
    (-422.409, -10.0, None),
    (-481.701, -45.985, 1.50138),  # 30
    (1521.7, -265.591, None),
    (INF, -10.919, None),
    (-7977.613, -60.0, 1.56019),
    (574.523, -1.368, None),
    (-4657.727, -47.88, 1.56019),  # 35
    (716.625, -0.684, None),
    (-277.94, -52.0, 1.50138),
    (3179.88, -10.32, None),
    (667.602, -20.0, 1.56019),
    (-468.367, -0.684, None),  # 40
    (-209.087, -57.0, 1.50138),
    (7010.9, -4.17, None),
    (1426.6, -20.0, 1.56019),
    (-180.418, -4.8, None),
    (-208.577, -44.4, 1.50138),  # 45
    (712.163, -0.684, None),
    (-207.093, -68.4, 1.56019),
    (-213.466, -4.8, None),
    (-172.836, -82.08, 1.50138),
    (1159.26, -15.333, None),  # 50
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694241A/embodiment-2")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
