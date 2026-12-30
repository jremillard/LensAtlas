"""Miniature camera lens, 6 elements, 7.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-5.86699, -0.000896118, 1.23087e-06),
    2: (-1.11462, 0.00518382, 0.000747793),
    3: (2.23083, 0.00229189, 9.11689e-05),
    4: (39.8608, -0.00107969, -0.000103444),
    5: (-26.6134, 0.000291291, -0.000580559),
    6: (32.5993, 0.00105064, -0.00038985),
    8: (-3.31035, 0.000936039, 4.4806e-05),
    9: (1.6217, -0.000130807, 0.000197962),
    10: (-18.4308, -0.00971624, 0.000568105),
    11: (-28.878, -0.010157, 0.000138466),
    12: (-90.0, -0.014773, -1.20913e-05),
    13: (-54.2659, -0.00867083, 0.000390008),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.194, 1.3, 1.62041),  # 1
    (2.2, 2.67, None),
    (6.346, 1.4, 1.5924),
    (-26.449, 0.5, None),
    (-41.518, 0.8, 1.80518),  # 5
    (14.348, 0.1, None),
    (INF, 0.1, None),
    (4.979, 1.2, 1.64),
    (-7.878, 3.48, None),
    (-7.653, 1.8, 1.5924),  # 10
    (-7.611, 0.5, None),
    (-12.407, 1.0, 1.84666),
    (52.342, 3.06453, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-1-wide-middle")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
