"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 7. Optiland 0.7.1.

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
DISTANCE = 852.4388  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.630076, -2.39607e-07, 5.84274e-11, -2.64553e-14, 4.60514e-19),
    2: (0.0, -2.16803e-08, 6.34962e-11, -2.28945e-14, 8.23373e-19),
    5: (-4.77638, -5.15458e-06, 1.56966e-09, -6.05097e-13, 1.35551e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (97.489, 16.25, 1.494),  # 1
    (-2316.876, 57.1, None),
    (177.545, 14.05, 1.662),
    (-177.545, 61.04, None),
    (-48.311, 3.51, 1.494),  # 5
    (INF, 4.12, 1.4),
    (INF, 9.93, 1.507),
    (-2064.209, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-7")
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
