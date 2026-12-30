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
    5: (0.0, -2.5086e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.417, 4.8, 1.51633),  # 1
    (-103.351, 7.0, None),
    (-65.705, 1.8, 1.7352),
    (37.143, 3.0, None),
    (45.151, 4.0, 1.49176),  # 5
    (-84.074, 25.658, None),
    (INF, 34.0, 1.56883),
    (INF, 4.5, None),
    (INF, 32.0, 1.56883),
    (INF, 18.729, None),  # 10
    (64.332, 1.5, 1.80518),
    (13.062, 8.5, 1.60311),
    (-16.703, 0.5, None),
    (18.961, 4.5, 1.6968),
    (-110.195, 12.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6118585A/embodiment-3")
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
