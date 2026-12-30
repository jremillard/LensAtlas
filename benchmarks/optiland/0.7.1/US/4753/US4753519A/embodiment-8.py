"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 8. Optiland 0.7.1.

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
DISTANCE = 854.2369  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.579979, -2.3724e-07, 5.47455e-11, -2.59253e-14, 1.58578e-18),
    2: (0.0, -5.00883e-08, 5.4434e-11, -2.08555e-14, 1.56249e-18),
    5: (-3.97953, -5.31545e-06, 2.11712e-09, -7.50059e-13, 1.37462e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.025, 19.01, 1.494),  # 1
    (-765.802, 62.62, None),
    (161.096, 13.83, 1.662),
    (-197.805, 50.37, None),
    (-44.078, 5.19, 1.494),  # 5
    (-86.427, 3.02, 1.4),
    (INF, 9.77, 1.507),
    (-2031.043, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-8")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
