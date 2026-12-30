"""Projection television lens with liquid cooling, 100 mm F/1.05, embodiment 6. Optiland 0.7.1.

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
DISTANCE = 855.6321  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.52586, -2.22574e-07, 3.99679e-11, -2.44869e-14, 3.09552e-18),
    5: (-5.52339, -5.68908e-06, 2.07717e-09, -6.966e-13, 1.34247e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.766, 19.07, 1.494),  # 1
    (-673.529, 63.64, None),
    (166.857, 13.87, 1.662),
    (-193.161, 49.95, None),
    (-44.199, 3.47, 1.494),  # 5
    (INF, 4.77, 1.4),
    (INF, 9.79, 1.507),
    (-2036.625, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-6")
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
