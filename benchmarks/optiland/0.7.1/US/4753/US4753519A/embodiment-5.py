"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 5. Optiland 0.7.1.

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
DISTANCE = 857.2464  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.525626, -2.24405e-07, 5.74635e-11, -2.46801e-14, 1.51322e-18),
    2: (0.0, -2.9359e-08, 5.7343e-11, -2.077e-14, 1.67919e-18),
    5: (-3.6078, -4.72438e-06, 1.80837e-09, -7.86544e-13, 1.76583e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (90.921, 19.08, 1.494),  # 1
    (-813.559, 63.02, None),
    (139.699, 13.88, 1.591),
    (-187.594, 50.42, None),
    (-44.236, 3.47, 1.494),  # 5
    (INF, 4.77, 1.4),
    (INF, 9.8, 1.507),
    (-2038.307, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-5")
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
