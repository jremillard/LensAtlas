"""Telescope with image stabilizing, 8 elements, about 8.1×. Optiland 0.7.1.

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
    2: (0.0, 3.748e-07, -7.612e-11),
    12: (0.0, -0.0003447, 3.623e-06),
    14: (-1.0, -4.6e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (72.461, 4.0, 1.49176),  # 1
    (-247.767, 9.47, None),
    (32.0, 4.368, 1.51633),
    (-98.313, 1.5, None),
    (-91.298, 3.0, 1.60342),  # 5
    (33.823, 28.958, None),
    (INF, 34.0, 1.56883),
    (INF, 2.0, None),
    (INF, 32.0, 1.56883),
    (INF, 5.0, None),  # 10
    (-56.954, 4.0, 1.49176),
    (35.848, 6.842, None),
    (23.936, 6.77, 1.49176),
    (-10.075, 0.7, None),
    (-11.19, 2.0, 1.58547),  # 15
    (25.294, 0.2, None),
    (24.157, 6.2, 1.49176),
    (-15.26, 0.5, None),
    (22.703, 3.5, 1.60311),
    (-75.123, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6198575B1/embodiment-5")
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
out["f_objective"] = focal_length(build(ROWS[0:6], first=1))
out["vergence"] = None  # this program cannot calculate it
print(json.dumps(out))
