"""Viewfinder, angular magnification 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -9.9392e-05, -9.5172e-07),
    5: (0.6227, 0.00090365, -3.7762e-06),
    7: (0.0, -0.00027618, 9.5921e-07),
    9: (0.0, -6.9141e-05, -5.4148e-07),
    15: (0.0, -0.00011126, 1.2111e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.5, 1.49176),  # 1
    (INF, 1.4, None),
    (28.41, 2.148, 1.49176),
    (-18.025, 4.095, None),
    (-8.417, 1.067, 1.58547),  # 5
    (10.997, 11.799, None),
    (19.119, 5.523, 1.49176),
    (-10.325, 19.843, None),
    (12.105, 8.46, 1.49176),
    (INF, 0.8, 1.51633),  # 10
    (INF, 7.757, 1.49176),
    (INF, 0.5, None),
    (INF, 17.3, 1.49176),
    (INF, 1.2, None),
    (25.516, 1.808, 1.49176),  # 15
    (-15.526, 1.2, None),
    (INF, 1.5, 1.49176),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6021002A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["fe"] = focal_length(build(ROWS[6:12], first=7))
out["dioptre"] = None  # this program cannot calculate it
print(json.dumps(out))
