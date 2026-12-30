"""Catadioptric telescope with 100 m focal length, F/80. Optiland 0.7.1.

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

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3750.0, -1757.8125, "mirror"),  # 1
    (-234.375, 1757.8125, "mirror"),
    (INF, 2638.5, None),
    (406.054687, 14.0625, 1.435),
    (-451.523438, 2.285156, None),  # 5
    (-434.121094, 7.792969, 1.65426),
    (-5462.285156, 600.878906, None),
    (126.972656, 12.480469, 1.435),
    (-270.820312, 2.402344, None),
    (-504.375, 7.03125, 1.65426),  # 10
    (534.609375, 123.046875, None),
    (-60.410156, 4.6875, 1.65426),
    (-72.714844, 161.5, None),
    (INF, 35.9, None),
    (30.576, 3.1122, 1.65426),  # 15
    (24.8794, 9.1637, None),
    (20.5751, 3.89025, 1.435),
    (-51.76535, 0.9646, None),
    (88.1062, 3.1122, 1.65426),
    (13.8957, 1.1466, None),  # 20
    (15.77485, 3.89025, 1.435),
    (-55.3371, 510.7644, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4768869A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
