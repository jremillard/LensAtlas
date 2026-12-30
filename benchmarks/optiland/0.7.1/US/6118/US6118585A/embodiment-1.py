"""Binocular telescope with a lens that steadies the picture. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    5: (0.0, -1.4e-06),
    12: (0.0, -1.2e-05),
    14: (-1.0, -4.6e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.0, 4.8, 1.51633),  # 1
    (-111.871, 12.0, None),
    (-37.7, 1.8, 1.64769),
    (44.77, 4.0, None),
    (60.0, 3.0, 1.5258),  # 5
    (-101.037, 6.57, None),
    (INF, 34.0, 1.56883),
    (INF, 4.5, None),
    (INF, 32.0, 1.56883),
    (INF, 5.8, None),  # 10
    (-93.62, 4.0, 1.49176),
    (93.62, 14.83, None),
    (23.936, 6.77, 1.49176),
    (-10.075, 0.7, None),
    (-11.19, 2.0, 1.58547),  # 15
    (25.294, 0.2, None),
    (24.157, 6.2, 1.49176),
    (-15.26, 0.5, None),
    (22.703, 3.5, 1.60311),
    (-75.123, 12.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6118585A/embodiment-1")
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
out["fl_1"] = focal_length(build(ROWS[0:2], first=1))
out["fl_2"] = focal_length(build(ROWS[2:4], first=3))
out["fl_3"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
