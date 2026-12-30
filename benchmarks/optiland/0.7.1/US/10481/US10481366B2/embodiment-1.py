"""Miniature camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0691, 0.012819, -0.012774, 0.0071902, -0.01907, 0.0),
    2: (-36.984, -0.0073735, -0.079849, 0.023367, 0.0026266, 0.0),
    3: (0.0, 0.074005, -0.073221, 0.019838, 0.025006, 0.0),
    4: (14.763, 0.024962, 0.011805, -0.017987, 0.01034, 0.0),
    5: (0.0, -0.069792, -0.0076877, 0.032156, -0.031754, 0.0),
    6: (0.0, -0.0068123, -0.082799, 0.058992, -0.020776, 0.0),
    7: (-101.54, -0.0011014, -0.017923, -0.067548, 0.056115, -0.018166),
    8: (-7.9624, 0.034197, -0.033333, 0.0079714, -0.00069532, 1.0098e-05),
    9: (-10.389, -0.090596, 0.022209, -0.0037819, 0.00050937, -4.6163e-05),
    10: (-6.3248, -0.049536, 0.011043, -0.001978, 0.00019725, -9.8808e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.763, 0.9, 1.534),  # 1
    (-5.672, 0.063, None),
    (-9.198, 0.364, 1.614),
    (4.163, 0.308, None),
    (14.875, 0.551, 1.534),  # 5
    (11.495, 0.305, None),
    (-4.748, 0.9, 1.614),
    (-5.587, 0.058, None),
    (2.809, 0.9, 1.534),
    (1.784, 0.3, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.7, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10481366B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
