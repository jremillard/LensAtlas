"""Eyepiece, 3 elements, 20.8 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (56.6439, -5.62831e-05, 6.75349e-07, -1.50339e-08, 2.87531e-11, 0.0, 0.0),
    8: (-3.11333, -0.000243312, 1.68224e-06, -1.56038e-08, 6.40509e-11, -3.21126e-13, 1.33351e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.5168),  # 1
    (INF, 11.21, None),
    (INF, 3.0, 1.713),
    (-22.5376, 2.11, None),
    (-9.2, 1.1, 1.92286),  # 5
    (-14.9124, 0.2, None),
    (70.9614, 6.5, 1.49023),
    (-10.7119, 19.731007, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9042025B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
