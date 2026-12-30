"""Projection lens for a television tube, corrected for heat. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 1.68942e-05, -2.5033e-06, 5.91103e-08, -1.90038e-09, -3.05387e-12, 4.19677e-13, 0.0, -1.40839e-17),
    2: (0.0, -8.76774e-06, 1.87831e-06, -9.33932e-08, 1.69119e-09, 1.00747e-13, -1.17847e-13, 0.0, 6.66865e-17),
    5: (0.0, -2.30678e-06, -4.9961e-07, 5.30881e-09, -1.10262e-09, 7.37703e-11, -8.25932e-13, 0.0, -5.90196e-17),
    6: (0.0, -8.87462e-06, -8.88655e-07, -1.33587e-07, 2.85493e-09, 1.38636e-11, -6.06054e-13, 0.0, 2.7937e-17),
    7: (0.0, -6.1864e-06, -3.71957e-06, 1.82565e-07, -9.30718e-09, 4.28082e-11, 3.33172e-12, 0.0, -4.98459e-16),
    8: (0.0, -4.83849e-05, 3.39259e-06, -1.09831e-07, -9.75855e-10, -9.38666e-12, 2.11516e-12, 0.0, -2.47364e-16),
    9: (0.0, -0.000334528, 2.58582e-05, -9.20688e-07, 6.73642e-09, 5.74517e-12, 5.9336e-12, 0.0, -3.0779e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.583, 6.5, 1.49383),  # 1
    (126.617, 13.9, None),
    (154.637, 21.0, 1.59142),
    (-96.571, 1.02, None),
    (184.87, 10.5, 1.49383),  # 5
    (211.081, 10.95, None),
    (-1347.357, 10.0, 1.49383),
    (-92.136, 28.85, None),
    (-47.322, 4.0, 1.49383),
    (-45.0, 9.24, 1.445),  # 10
    (INF, 14.1, 1.5656),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6081387A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["f_G1"] = focal_length(build(ROWS[0:2], first=1))
out["f_G2"] = focal_length(build(ROWS[2:4], first=3))
out["f_G34"] = focal_length(build(ROWS[4:8], first=5))
out["f0"] = None  # this program cannot calculate it
print(json.dumps(out))
