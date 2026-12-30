"""Relay lens of a rigid endoscope, 6 lenses, NA 0.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 5.98  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.49167e-05, 6.92624e-07, -2.78252e-08),
    9: (0.0, 4.49167e-05, -6.92624e-07, 2.78252e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.971, 27.02, 1.58913),  # 1
    (INF, 0.5, None),
    (22.22, 6.02, 1.43875),
    (-9.172, 7.29, 1.834),
    (-16.838, 2.03, None),  # 5
    (INF, 2.03, None),
    (16.838, 7.29, 1.834),
    (9.172, 6.02, 1.43875),
    (-22.22, 0.5, None),
    (INF, 27.02, 1.58913),  # 10
    (-16.971, 5.98, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11067788B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
