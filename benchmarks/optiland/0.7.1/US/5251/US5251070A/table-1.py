"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 51.91  # of the object

ROWS = [  # radius, thickness, index
    (-223.371, 20.0, 1.46799),  # 1
    (232.874, 6.0, None),
    (257.055, 32.0, 1.50855),
    (-146.386, 16.818, None),
    (376.776, 20.0, 1.50855),  # 5
    (-188.26, 1.0, None),
    (131.915, 16.0, 1.46799),
    (100.367, 30.0, None),
    (-122.526, 18.0, 1.50855),
    (182.282, 50.0, None),  # 10
    (INF, 20.0, 1.50855),
    (INF, 70.0, None),
    (INF, 20.0, 1.50855),
    (INF, 90.0, None),
    (INF, 20.0, 1.50855),  # 15
    (INF, 94.0, None),
    (INF, 20.0, 1.50855),
    (INF, 75.435, None),
    (-392.66, -75.435, "mirror"),
    (INF, 64.691, "mirror"),  # 20
    (72.1, 17.0, 1.46799),
    (329.873, 9.0, None),
    (-239.781, 11.0, 1.50855),
    (91.969, 5.3, None),
    (166.797, 13.8, 1.46799),  # 25
    (-374.866, 0.2, None),
    (93.741, 11.096, 1.50855),
    (40.662, 1.0, None),
    (40.807, 19.0, 1.46799),
    (-181.965, 1.2, None),  # 30
    (104.781, 12.8, 1.46799),
    (148.726, 17.381, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251070A/table-1")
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
