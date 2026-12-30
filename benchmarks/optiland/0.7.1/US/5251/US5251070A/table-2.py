"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 71.91  # of the object

ROWS = [  # radius, thickness, index
    (-331.269, 20.0, 1.46799),  # 1
    (247.759, 4.0, None),
    (242.788, 32.0, 1.50855),
    (-149.834, 16.818, None),
    (381.244, 20.0, 1.50855),  # 5
    (-251.08, 1.0, None),
    (181.255, 16.0, 1.46799),
    (111.725, 30.0, None),
    (-116.618, 18.0, 1.50855),
    (374.749, 50.0, None),  # 10
    (INF, 20.0, 1.50855),
    (INF, 70.0, None),
    (INF, 20.0, 1.50855),
    (INF, 90.0, None),
    (INF, 20.0, 1.50855),  # 15
    (INF, 94.0, None),
    (INF, 20.0, 1.50855),
    (INF, 75.435, None),
    (-161.3, 22.0, 1.50855),
    (-184.047, 2.0, None),  # 20
    (-414.28, -2.0, "mirror"),
    (-184.047, -22.0, 1.50855),
    (-161.3, -75.435, None),
    (INF, 64.691, "mirror"),
    (72.301, 17.0, 1.46799),  # 25
    (150.614, 11.0, None),
    (-159.386, 11.0, 1.50855),
    (7177.924, 3.3, None),
    (161.829, 13.8, 1.46799),
    (-197.51, 0.2, None),  # 30
    (124.113, 11.096, 1.50855),
    (33.879, 1.0, None),
    (34.202, 19.0, 1.46799),
    (196.355, 1.2, None),
    (92.275, 12.8, 1.46799),  # 35
    (310.07, 17.381, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251070A/table-2")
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
