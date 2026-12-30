"""Unit magnification lithography lens for 248 nm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 125.0  # of the object

ROWS = [  # radius, thickness, index
    (-607.544, 6.0, 1.50832),  # 1
    (-122.166, 0.5, None),
    (359.37, 11.752, 1.50832),
    (-267.589, 3.4, None),
    (105.008, 14.0, 1.50832),  # 5
    (-351.306, 0.5, None),
    (73.423, 6.469, 1.50832),
    (147.734, 35.243, None),
    (-532.703, 13.874, 1.50832),
    (32.569, 4.5, None),  # 10
    (INF, 4.5, None),
    (-32.569, 13.874, 1.50832),
    (532.703, 35.243, None),
    (-147.734, 6.469, 1.50832),
    (-73.423, 0.5, None),  # 15
    (351.306, 14.0, 1.50832),
    (-105.008, 3.4, None),
    (267.589, 11.752, 1.50832),
    (-359.37, 0.5, None),
    (122.166, 6.0, 1.50832),  # 20
    (607.544, 125.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5696631A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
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
